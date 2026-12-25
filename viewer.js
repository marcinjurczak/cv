(function () {
  'use strict';

  var pdfPane = document.getElementById('pdf-pane');
  var webPane = document.getElementById('web-pane');
  var btnPdf = document.getElementById('btn-view-pdf');
  var btnWeb = document.getElementById('btn-view-web');

  function isCompactViewport() {
    return window.matchMedia('(max-width: 767px)').matches;
  }

  function setMode(mode) {
    var showPdf = mode === 'pdf';
    if (pdfPane) pdfPane.classList.toggle('hidden', !showPdf);
    if (webPane) webPane.classList.toggle('hidden', showPdf);
    if (btnPdf) btnPdf.classList.toggle('is-active', showPdf);
    if (btnWeb) btnWeb.classList.toggle('is-active', !showPdf);
  }

  if (btnPdf) {
    btnPdf.addEventListener('click', function () {
      setMode('pdf');
    });
  }
  if (btnWeb) {
    btnWeb.addEventListener('click', function () {
      setMode('web');
    });
  }

  // Mobile and in-app browsers (e.g. LinkedIn iOS/Android) render the crisp HTML web view
  // immediately instead of hitting an unsupported inline PDF iframe or forced download.
  var params = new URLSearchParams(window.location.search);
  var requested = params.get('view');
  if (requested === 'web') {
    setMode('web');
  } else if (requested === 'pdf') {
    setMode('pdf');
  } else {
    setMode(isCompactViewport() ? 'web' : 'pdf');
  }
})();
