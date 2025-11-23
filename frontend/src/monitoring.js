// Simple client-side monitoring (placeholder)
window.addEventListener('error', function(event) {
  fetch('/api/monitoring/log', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      message: event.message,
      source: event.filename,
      lineno: event.lineno,
      colno: event.colno,
      error: event.error ? event.error.stack : null,
      timestamp: new Date().toISOString(),
    })
  });
});
