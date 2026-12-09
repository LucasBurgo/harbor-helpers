"""Executable acceptance checks for the local Harbor Helpers workflow.

These are automated checks, not simulated-customer or real-peer acceptance.
Run from the project directory: python -m unittest discover -s tests -v
"""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import copy
import sys
import tempfile
import threading
import unittest

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from server import DomainError, Store


PENDING = "Pending review"
CONFIRMED = "Confirmed"
DECLINED = "Declined"
SHIFT_IDS = ("pantry-packing", "park-cleanup", "donation-sorting")


class StoreAcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="harbor-helpers-check-")
        self.addCleanup(self.temp.cleanup)
        self.db_path = Path(self.temp.name) / "requests.sqlite3"
        self.store = Store(self.db_path)

    def create(self, label, shift=SHIFT_IDS[0]):
        return self.store.create_request(label, shift)

    def confirmed_count(self, shift=SHIFT_IDS[0]):
        return next(
            row["confirmed_count"]
            for row in self.store.state()["shifts"]
            if row["id"] == shift
        )

    def assert_rejected_without_changes(self, operation, status):
        before = copy.deepcopy(self.store.state())
        with self.assertRaises(DomainError) as caught:
            operation()
        self.assertEqual(caught.exception.status, status)
        self.assertTrue(caught.exception.code)
        self.assertTrue(caught.exception.message)
        self.assertEqual(self.store.state(), before)

    def test_starts_with_three_fixed_shifts_and_no_requests(self):
        state = self.store.state()
        self.assertEqual({row["id"] for row in state["shifts"]}, set(SHIFT_IDS))
        self.assertEqual(len(state["shifts"]), 3)
        self.assertEqual(state["requests"], [])
        for shift in state["shifts"]:
            self.assertTrue(shift["label"])
            self.assertEqual(shift["capacity"], 2)
            self.assertEqual(shift["confirmed_count"], 0)

    def test_valid_request_has_durable_identity_and_honest_pending_state(self):
        request = self.create("Volunteer One")
        self.assertTrue(request["id"])
        self.assertEqual(request["volunteer_label"], "Volunteer One")
        self.assertEqual(request["shift_id"], SHIFT_IDS[0])
        self.assertTrue(request["shift_label"])
        self.assertEqual(request["status"], PENDING)
        self.assertTrue(request["created_at"])
        self.assertEqual(self.store.state()["requests"], [request])
        self.assertEqual(self.confirmed_count(), 0)

    def test_invalid_labels_add_nothing_and_forty_characters_is_valid(self):
        for label in ("", "   ", "\t\n", "x" * 41, None, 123):
            with self.subTest(label=label):
                self.assert_rejected_without_changes(
                    lambda label=label: self.create(label), 400
                )
        self.assertEqual(self.create("x" * 40)["status"], PENDING)

    def test_unknown_or_invalid_shift_adds_nothing(self):
        for shift in ("missing-shift", "", None):
            with self.subTest(shift=shift):
                self.assert_rejected_without_changes(
                    lambda shift=shift: self.create("Volunteer One", shift), 400
                )

    def test_duplicate_check_trims_and_ignores_case_for_active_requests(self):
        first = self.create("  River  ")
        self.assert_rejected_without_changes(lambda: self.create("rIvEr"), 409)
        self.store.decide_request(first["id"], "confirm")
        self.assert_rejected_without_changes(lambda: self.create(" RIVER "), 409)

    def test_duplicate_check_uses_unicode_casefold(self):
        self.create("Straße")
        self.assert_rejected_without_changes(lambda: self.create("STRASSE"), 409)

    def test_declined_request_allows_new_request_but_keeps_history(self):
        first = self.create("River")
        declined = self.store.decide_request(first["id"], "decline")
        second = self.create(" river ")
        self.assertEqual(declined["status"], DECLINED)
        self.assertEqual(second["status"], PENDING)
        self.assertNotEqual(first["id"], second["id"])
        self.assertLess(first["created_order"], second["created_order"])
        self.assertEqual(
            [row["status"] for row in self.store.state()["requests"]],
            [DECLINED, PENDING],
        )

    def test_only_confirmed_requests_count_and_third_confirmation_is_atomic(self):
        requests = [self.create(f"Volunteer {number}") for number in range(4)]
        self.assertEqual(self.confirmed_count(), 0)
        for request in requests[:2]:
            self.assertEqual(
                self.store.decide_request(request["id"], "confirm")["status"],
                CONFIRMED,
            )
        self.assertEqual(self.confirmed_count(), 2)
        self.store.decide_request(requests[2]["id"], "decline")
        self.assertEqual(self.confirmed_count(), 2)
        self.assert_rejected_without_changes(
            lambda: self.store.decide_request(requests[3]["id"], "confirm"), 409
        )
        remaining = self.store.state()["requests"][-1]
        self.assertEqual(remaining["status"], PENDING)
        self.assertEqual(self.confirmed_count(), 2)

    def test_terminal_decisions_cannot_repeat_or_change_state(self):
        confirmed = self.create("Confirmed Volunteer")
        declined = self.create("Declined Volunteer")
        self.store.decide_request(confirmed["id"], "confirm")
        self.store.decide_request(declined["id"], "decline")
        for request in (confirmed, declined):
            for decision in ("confirm", "decline"):
                with self.subTest(request=request["id"], decision=decision):
                    self.assert_rejected_without_changes(
                        lambda request=request, decision=decision: self.store.decide_request(
                            request["id"], decision
                        ),
                        409,
                    )
        self.assertEqual(self.confirmed_count(), 1)

    def test_unknown_request_or_decision_cannot_mutate_records(self):
        request = self.create("Volunteer One")
        self.assert_rejected_without_changes(
            lambda: self.store.decide_request("does-not-exist", "confirm"), 404
        )
        for decision in ("cancel", "Confirmed", "", None):
            with self.subTest(decision=decision):
                self.assert_rejected_without_changes(
                    lambda decision=decision: self.store.decide_request(
                        request["id"], decision
                    ),
                    400,
                )

    def test_same_volunteer_can_request_different_shifts_with_independent_capacity(self):
        for shift in SHIFT_IDS:
            for label in ("Volunteer One", "Volunteer Two"):
                request = self.create(label, shift)
                self.store.decide_request(request["id"], "confirm")
            self.assertEqual(self.confirmed_count(shift), 2)
        self.assertEqual(len(self.store.state()["requests"]), 6)

    def test_restart_preserves_records_duplicates_capacity_and_order(self):
        requests = [self.create(f"Volunteer {number}") for number in range(4)]
        for request in requests[:2]:
            self.store.decide_request(request["id"], "confirm")
        self.store.decide_request(requests[2]["id"], "decline")
        before_restart = copy.deepcopy(self.store.state())
        orders = [row["created_order"] for row in before_restart["requests"]]
        self.assertEqual(orders, sorted(set(orders)))

        self.store = Store(self.db_path)
        self.assertEqual(self.store.state(), before_restart)
        self.assert_rejected_without_changes(lambda: self.create(" VOLUNTEER 0 "), 409)
        self.assert_rejected_without_changes(
            lambda: self.store.decide_request(requests[3]["id"], "confirm"), 409
        )
        later = self.create("New Volunteer", SHIFT_IDS[1])
        self.assertGreater(later["created_order"], orders[-1])
        self.assertEqual(self.confirmed_count(), 2)

    def test_concurrent_confirmation_never_exceeds_two_places(self):
        requests = [self.create(f"Concurrent {number}") for number in range(8)]
        stores = [Store(self.db_path) for _ in requests]
        barrier = threading.Barrier(len(requests))

        def try_confirm(item):
            store, request = item
            barrier.wait(timeout=10)
            try:
                return ("confirmed", store.decide_request(request["id"], "confirm"))
            except DomainError as error:
                return ("rejected", error.status)

        with ThreadPoolExecutor(max_workers=len(requests)) as executor:
            results = list(executor.map(try_confirm, zip(stores, requests)))
        self.assertEqual(sum(kind == "confirmed" for kind, _ in results), 2)
        self.assertEqual(
            [value for kind, value in results if kind == "rejected"], [409] * 6
        )
        state = self.store.state()
        self.assertEqual(self.confirmed_count(), 2)
        self.assertEqual(sum(row["status"] == CONFIRMED for row in state["requests"]), 2)
        self.assertEqual(sum(row["status"] == PENDING for row in state["requests"]), 6)


if __name__ == "__main__":
    unittest.main()
