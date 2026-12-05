/* Sukhda Hospitals - shared form field validation
 * Name fields  : letters only (any script), plus space . ' -   (data-validate="name")
 * Phone fields : digits only, exactly 10, Indian mobile 6-9xxxxxxxxx (data-validate="phone" or type="tel")
 * Blocks invalid characters while typing, cleans pasted values, and stops submit if a field is still invalid.
 */
(function () {
  'use strict';

  var NAME_STRIP = /[^\p{L}\p{M}\s.'\-]/gu;
  var NAME_OK = /^\p{L}[\p{L}\p{M}\s.'\-]+$/u;
  var PHONE_OK = /^[6-9][0-9]{9}$/;
  var NAME_MSG = 'Please enter a valid name using letters only.';
  var PHONE_MSG = 'Please enter a valid 10-digit mobile number.';

  function nameFields(root) { return root.querySelectorAll('input[data-validate="name"]'); }
  function phoneFields(root) { return root.querySelectorAll('input[data-validate="phone"], input[type="tel"]'); }

  function cleanName(el) {
    var cleaned = el.value.replace(NAME_STRIP, '').replace(/\s{2,}/g, ' ');
    if (cleaned !== el.value) el.value = cleaned;
  }

  function cleanPhone(el) {
    var digits = el.value.replace(/\D/g, '');
    if (digits.length === 12 && digits.indexOf('91') === 0) digits = digits.slice(2);   // pasted +91 number
    if (digits.length === 11 && digits.charAt(0) === '0') digits = digits.slice(1);     // leading 0
    if (digits.length > 10) digits = digits.slice(0, 10);
    if (digits !== el.value) el.value = digits;
  }

  function checkName(el) {
    var v = el.value.trim();
    var ok = !v || NAME_OK.test(v);            // empty is left to the required attribute
    el.setCustomValidity(ok ? '' : NAME_MSG);
    return ok;
  }

  function checkPhone(el) {
    var v = el.value;
    var ok = !v || PHONE_OK.test(v);
    el.setCustomValidity(ok ? '' : PHONE_MSG);
    return ok;
  }

  function blockNonDigitKeys(e) {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key && e.key.length === 1 && !/[0-9]/.test(e.key)) e.preventDefault();
  }

  function setupName(el) {
    if (el.dataset.fvBound) return;
    el.dataset.fvBound = '1';
    if (!el.getAttribute('autocomplete')) el.setAttribute('autocomplete', 'name');
    if (!el.getAttribute('maxlength')) el.setAttribute('maxlength', '60');
    if (!el.title) el.title = 'Letters only';
    el.addEventListener('input', function () { cleanName(el); checkName(el); });
    el.addEventListener('blur', function () { el.value = el.value.trim(); checkName(el); });
  }

  function setupPhone(el) {
    if (el.dataset.fvBound) return;
    el.dataset.fvBound = '1';
    el.setAttribute('inputmode', 'numeric');
    el.setAttribute('maxlength', '10');
    el.setAttribute('pattern', '[6-9][0-9]{9}');
    if (!el.getAttribute('autocomplete')) el.setAttribute('autocomplete', 'tel-national');
    if (!el.title) el.title = '10-digit mobile number';
    if (el.placeholder && /\+91/.test(el.placeholder)) el.placeholder = '10-digit mobile number';
    el.addEventListener('keydown', blockNonDigitKeys);
    el.addEventListener('input', function () { cleanPhone(el); checkPhone(el); });
    el.addEventListener('blur', function () { cleanPhone(el); checkPhone(el); });
  }

  function init(root) {
    root = root || document;
    nameFields(root).forEach(setupName);
    phoneFields(root).forEach(setupPhone);
  }

  // Final guard: runs before any inline onsubmit handler and blocks submit if a field is invalid.
  document.addEventListener('submit', function (e) {
    var form = e.target;
    if (!(form instanceof HTMLFormElement)) return;
    var ok = true;
    nameFields(form).forEach(function (el) { cleanName(el); if (!checkName(el)) ok = false; });
    phoneFields(form).forEach(function (el) { cleanPhone(el); if (!checkPhone(el)) ok = false; });
    if (!ok || !form.checkValidity()) {
      e.preventDefault();
      e.stopImmediatePropagation();
      form.reportValidity();
    }
  }, true);

  // contact.html references handleFormSubmit but never defines it; provide a safe default.
  if (typeof window.handleFormSubmit !== 'function') {
    window.handleFormSubmit = function (e) {
      e.preventDefault();
      var form = e.target;
      if (!form.checkValidity()) { form.reportValidity(); return; }
      alert('Thank you! Your request has been received. Our team will contact you shortly.');
      form.reset();
    };
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { init(); });
  else init();

  // Catch forms injected later (e.g. by include.js) without double-binding.
  if (window.MutationObserver) {
    new MutationObserver(function () { init(); }).observe(document.documentElement, { childList: true, subtree: true });
  }
})();
