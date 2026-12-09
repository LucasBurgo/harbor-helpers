"use strict";

(() => {
  const $ = (id) => document.getElementById(id);
  const form = $("request-form");
  const labelInput = $("volunteer-label");
  const shiftSelect = $("shift-select");
  const saveButton = $("save-request");
  const pending = "Pending review";
  let snapshot = { shifts: [], requests: [] };
  let selectedReceiptId = null;
  let ready = false;
  let saving = false;
  const deciding = new Set();

  function element(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function showNotice(id, message, isError = false) {
    const notice = $(id);
    notice.textContent = message;
    notice.classList.toggle("notice-error", isError);
    notice.setAttribute("role", isError ? "alert" : "status");
    notice.hidden = !message;
  }

  async function api(path, options = {}) {
    let response;
    try {
      response = await fetch(path, { cache: "no-store", ...options, headers: { "Accept": "application/json", ...(options.body ? { "Content-Type": "application/json" } : {}), ...options.headers } });
    } catch {
      throw new Error("The local app could not be reached. Check that the server is running, then reload this page.");
    }
    let data;
    try { data = await response.json(); }
    catch { throw new Error("The server returned an unexpected response. Reload the page and try again."); }
    if (!response.ok) throw new Error(data.error?.message || "This action could not be saved. Please try again.");
    return data;
  }

  function statusBadge(status) {
    const kind = status === "Confirmed" ? "confirmed" : status === "Declined" ? "declined" : "pending";
    return element("span", `status status-${kind}`, status);
  }

  function renderShifts() {
    const container = $("shift-cards");
    container.replaceChildren();
    snapshot.shifts.forEach((shift) => {
      const full = shift.confirmed_count >= shift.capacity;
      const card = element("article", "shift-card");
      card.setAttribute("aria-label", `${shift.label}: ${shift.confirmed_count} of ${shift.capacity} places confirmed`);
      const top = element("div", "shift-top");
      top.append(element("h3", "shift-name", shift.label), element("span", `shift-status${full ? " is-full" : ""}`, full ? "Full" : "Places available"));
      const capacity = element("div", "capacity-row");
      const number = element("span", "capacity-number", String(shift.confirmed_count));
      number.append(element("span", "", ` / ${shift.capacity}`));
      capacity.append(number, element("span", "capacity-caption", "confirmed"));
      const track = element("div", "capacity-track");
      track.setAttribute("aria-hidden", "true");
      for (let i = 0; i < shift.capacity; i += 1) track.append(element("span", `capacity-place${i < shift.confirmed_count ? " is-filled" : ""}`));
      card.append(top, capacity, track);
      container.append(card);
    });
    const previousShift = shiftSelect.value;
    shiftSelect.replaceChildren(new Option("Choose a shift", ""));
    snapshot.shifts.forEach((shift) => shiftSelect.add(new Option(shift.label, shift.id)));
    shiftSelect.value = snapshot.shifts.some((shift) => shift.id === previousShift) ? previousShift : "";
  }

  function renderReceipt() {
    const request = snapshot.requests.find((record) => record.id === selectedReceiptId);
    $("receipt-panel").hidden = !request;
    if (!request) return;
    const content = $("receipt-content");
    content.replaceChildren();
    const details = element("dl", "receipt-grid");
    [["Volunteer", request.volunteer_label], ["Shift", request.shift_label], ["Request ID", request.id]].forEach(([label, value]) => {
      const field = element("div", "receipt-field");
      field.append(element("dt", "", label), element("dd", label === "Request ID" ? "receipt-reference" : "", value));
      details.append(field);
    });
    const statusField = element("div", "receipt-field");
    const statusValue = element("dd");
    statusValue.append(statusBadge(request.status));
    statusField.append(element("dt", "", "Saved status"), statusValue);
    details.append(statusField);
    const meaning = request.status === pending
      ? "Awaiting a coordinator decision. No place is reserved and no waitlist position is promised."
      : request.status === "Confirmed"
        ? "A place is allocated for this shift. This decision is final in the demo."
        : "The request was declined. No place is allocated. A new request may be entered later.";
    content.append(details, element("p", "receipt-copy", meaning));
  }

  function renderQueue() {
    const list = $("request-list");
    list.replaceChildren();
    $("request-total").textContent = String(snapshot.requests.length);
    const pendingCount = snapshot.requests.filter((record) => record.status === pending).length;
    $("pending-total").textContent = `${pendingCount} awaiting review`;
    if (!snapshot.requests.length) {
      const empty = element("div", "empty-state");
      const illustration = element("div", "empty-illustration");
      illustration.setAttribute("aria-hidden", "true");
      empty.append(illustration, element("h3", "", "Your first helping hand starts here."), element("p", "", "Add an invented volunteer request. It will appear here, ready for your review."));
      list.append(empty);
      return;
    }
    snapshot.requests.forEach((request) => {
      const row = element("article", `request-row${request.id === selectedReceiptId ? " is-selected" : ""}`);
      row.dataset.requestId = request.id;
      row.setAttribute("aria-label", `${request.volunteer_label}, ${request.shift_label}, ${request.status}`);
      const top = element("div", "request-top");
      const volunteer = element("div", "volunteer-block");
      const avatar = element("span", "volunteer-avatar", Array.from(request.volunteer_label.trim())[0]?.toUpperCase() || "V");
      avatar.setAttribute("aria-hidden", "true");
      const info = element("div", "volunteer-info");
      info.append(element("h3", "volunteer-name", request.volunteer_label), element("p", "request-shift", request.shift_label));
      volunteer.append(avatar, info);
      top.append(volunteer, statusBadge(request.status));
      const bottom = element("div", "request-bottom");
      const reference = element("div", "request-reference");
      const view = element("button", "button button-text", "View saved request");
      view.type = "button";
      view.setAttribute("aria-label", `View saved request for ${request.volunteer_label}`);
      view.addEventListener("click", () => {
        selectedReceiptId = request.id;
        renderQueue();
        renderReceipt();
        $("receipt-panel").focus({ preventScroll: false });
      });
      reference.append(element("span", "request-id", request.id), view);
      const actions = element("div", "request-actions");
      if (request.status === pending) {
        [ ["confirm", "Confirm", "button button-primary"], ["decline", "Decline", "button"] ].forEach(([decision, text, className]) => {
          const button = element("button", className, deciding.has(request.id) ? "Saving…" : text);
          button.type = "button";
          button.disabled = !ready || deciding.has(request.id);
          button.dataset.decision = decision;
          button.setAttribute("aria-label", `${text} request for ${request.volunteer_label}`);
          button.addEventListener("click", () => decide(request.id, decision));
          actions.append(button);
        });
      } else {
        actions.append(element("span", "decision-note", request.status === "Confirmed" ? "Place allocated" : "Request closed"));
      }
      bottom.append(reference, actions);
      row.append(top, bottom);
      list.append(row);
    });
  }

  function updateForm() {
    saveButton.disabled = !ready || saving;
    labelInput.disabled = saving;
    shiftSelect.disabled = !ready || saving;
    saveButton.textContent = saving ? "Saving request…" : "Save request";
  }

  async function refresh() {
    const data = await api("/api/state");
    if (!Array.isArray(data.shifts) || !Array.isArray(data.requests)) throw new Error("The saved workspace could not be loaded. Reload the page and try again.");
    snapshot = data;
    ready = true;
    showNotice("connection-error", "");
    renderShifts();
    renderQueue();
    renderReceipt();
    updateForm();
  }

  async function decide(id, decision) {
    if (!ready || deciding.has(id)) return;
    const request = snapshot.requests.find((record) => record.id === id);
    if (!request || request.status !== pending) return;
    selectedReceiptId = id;
    deciding.add(id);
    showNotice("form-notice", "");
    showNotice("queue-notice", "");
    renderQueue();
    renderReceipt();
    let decisionSaved = false;
    try {
      const data = await api(`/api/requests/${encodeURIComponent(id)}/decision`, { method: "POST", body: JSON.stringify({ decision }) });
      decisionSaved = true;
      selectedReceiptId = data.request.id;
      await refresh();
      showNotice("queue-notice", decision === "confirm" ? `${data.request.volunteer_label} is confirmed. A place is now allocated for ${data.request.shift_label}.` : `${data.request.volunteer_label} was declined. No place is allocated.`);
    } catch (error) {
      ready = false;
      updateForm();
      renderQueue();
      showNotice("queue-notice", decisionSaved ? "The decision was saved, but the workspace could not refresh. Reload to see the saved result." : `${request.volunteer_label} · ${request.shift_label}: ${error.message}`, true);
      try { await refresh(); }
      catch {
        ready = false;
        updateForm();
        showNotice("connection-error", "Could not refresh saved availability. Reload before making another decision.", true);
      }
    } finally {
      deciding.delete(id);
      renderQueue();
      const row = Array.from($("request-list").children).find((item) => item.dataset.requestId === id);
      const nextFocus = row?.querySelector("[data-decision]") || row?.querySelector("button");
      nextFocus?.focus({ preventScroll: true });
    }
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    if (saving || !ready) return;
    const label = labelInput.value.trim();
    if (!label) {
      showNotice("form-notice", "Enter an invented volunteer label with at least one nonblank character.", true);
      labelInput.focus();
      return;
    }
    if (Array.from(label).length > 40) {
      showNotice("form-notice", "Use a volunteer label of 40 characters or fewer.", true);
      labelInput.focus();
      return;
    }
    saving = true;
    updateForm();
    showNotice("form-notice", "");
    let requestSaved = false;
    try {
      const data = await api("/api/requests", { method: "POST", body: JSON.stringify({ volunteer_label: label, shift_id: shiftSelect.value }) });
      requestSaved = true;
      selectedReceiptId = data.request.id;
      labelInput.value = "";
      await refresh();
      showNotice("form-notice", `Saved ${data.request.id}: Pending review. No place is reserved.`);
    } catch (error) {
      if (requestSaved) {
        ready = false;
        renderQueue();
        showNotice("connection-error", "Could not refresh saved requests. Reload before entering another request.", true);
      }
      showNotice("form-notice", requestSaved ? "The request was saved, but the workspace could not refresh. Reload to see the saved request." : error.message, true);
    } finally {
      saving = false;
      updateForm();
      labelInput.focus({ preventScroll: true });
    }
  });

  refresh().catch((error) => {
    ready = false;
    updateForm();
    $("shift-cards").replaceChildren(element("p", "loading-copy", "Shift availability is currently unavailable."));
    $("request-list").replaceChildren(element("p", "loading-copy queue-loading", "Requests could not be loaded. Your saved records are kept on this computer."));
    $("pending-total").textContent = "Unavailable";
    showNotice("connection-error", error.message, true);
  });
})();
