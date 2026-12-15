const preferenceKey = "luzinterior.music";
type Preference = "enabled" | "muted" | null;

function readPreference(): Preference {
  try {
    const value = localStorage.getItem(preferenceKey);
    return value === "enabled" || value === "muted" ? value : null;
  } catch {
    return null;
  }
}

function initializeMusic() {
  const audio = document.querySelector(".pilot-audio audio");
  const template = document.querySelector("#music-preference-template");
  if (
    !(audio instanceof HTMLAudioElement) ||
    !(template instanceof HTMLTemplateElement)
  )
    return;
  const button = template.content.querySelector("button")?.cloneNode(true);
  if (!(button instanceof HTMLButtonElement)) return;
  const player = audio;
  const control = button;
  const toolbar = player.closest(".pilot-audio");
  if (!toolbar) return;

  let preference = readPreference();

  function remember(value: Exclude<Preference, null>) {
    preference = value;
    try {
      localStorage.setItem(preferenceKey, value);
    } catch {
      // The controls still work if storage is unavailable.
    }
  }

  function isAudible() {
    return (
      !player.paused && !player.ended && !player.muted && player.volume > 0
    );
  }

  function updateControl() {
    control.textContent = isAudible() ? "Silenciar música" : "Activar música";
  }

  function startMusic() {
    player.muted = false;
    if (player.volume === 0) player.volume = 1;
    // The browser may require a click on the current page.
    void player.play().catch(updateControl);
  }

  function applyPreference() {
    if (preference === "enabled") {
      startMusic();
    } else {
      player.muted = preference === "muted";
      if (player.muted) player.pause();
    }
    updateControl();
  }

  control.addEventListener("click", () => {
    remember(isAudible() ? "muted" : "enabled");
    applyPreference();
  });

  player.addEventListener("play", () => {
    if (!player.muted && player.volume > 0 && preference !== "enabled") {
      remember("enabled");
    }
    updateControl();
  });
  player.addEventListener("pause", updateControl);
  player.addEventListener("ended", updateControl);
  player.addEventListener("volumechange", () => {
    if (!player.paused) {
      const value = player.muted || player.volume === 0 ? "muted" : "enabled";
      if (value !== preference) remember(value);
    }
    updateControl();
  });

  window.addEventListener("storage", (event) => {
    if (event.key !== preferenceKey && event.key !== null) return;
    const saved = readPreference();
    if (saved === preference) return;
    preference = saved;
    if (saved !== "enabled") applyPreference();
  });

  window.addEventListener("pageshow", (event) => {
    if (!event.persisted) return;
    preference = readPreference();
    applyPreference();
  });

  toolbar.append(control);
  applyPreference();
}

initializeMusic();
