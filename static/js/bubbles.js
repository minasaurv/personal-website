const container = document.getElementById("bubbles");

if (container) {
  container.className = "pointer-events-none fixed top-0 left-0 w-screen h-screen";
  container.setAttribute("aria-hidden", "true");

  for (let index = 0; index < 30; index += 1) {
    const size = 40 + Math.random() * 60;
    const bubble = document.createElement("span");
    bubble.className = "absolute rounded-full opacity-30";
    bubble.style.width = `${size}px`;
    bubble.style.height = `${size}px`;
    bubble.style.left = `${Math.random() * (100 - (size / window.innerWidth) * 100)}%`;
    bubble.style.top = `${Math.random() * (100 - (size / window.innerHeight) * 100)}%`;
    bubble.style.background = "radial-gradient(circle at 30% 30%, #a78bfa 60%, #6d28d9 100%)";
    bubble.style.filter = "blur(2px)";
    bubble.style.boxShadow = "0 0 0 3px rgba(255,255,255,0.5)";
    bubble.style.zIndex = "1";
    bubble.style.animation = "bounce-slow 6s ease-in-out infinite";
    bubble.style.animationDelay = `${Math.random() * 4}s`;

    const highlight = document.createElement("span");
    highlight.setAttribute("aria-hidden", "true");
    highlight.style.position = "absolute";
    highlight.style.top = "12%";
    highlight.style.left = "14%";
    highlight.style.width = "32%";
    highlight.style.height = "10%";
    highlight.style.borderRadius = "40% 60% 60% 40% / 60% 40% 60% 40%";
    highlight.style.background =
      "linear-gradient(90deg, rgba(255,255,255,0.7), rgba(255,255,255,0.1))";
    highlight.style.transform = "rotate(-18deg)";
    highlight.style.pointerEvents = "none";
    highlight.style.zIndex = "2";
    bubble.appendChild(highlight);

    container.appendChild(bubble);
  }
}
