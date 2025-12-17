self.addEventListener("push", function(event) {
  const data = event.data.json();
  const options = {
    body: data.body,
    icon: "/static/icon.png",   // optional icon
    badge: "/static/badge.png" // optional badge
  };
  event.waitUntil(
    self.registration.showNotification(data.title, options)
  );
});