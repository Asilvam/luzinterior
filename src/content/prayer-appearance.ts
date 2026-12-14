import visuals from "./prayer-visuals.json";

export function prayerAppearance(path: string) {
  const route = path.replace(/\/?$/, "/") as keyof typeof visuals;
  const visual = visuals[route];
  const background = (asset: string | null, color: string) =>
    asset ? `${color} url("${asset}") repeat` : color;

  return {
    wallpaper: background(visual.wallpaper, visual.base),
    frame: {
      "--prayer-panel": background(visual.panel, visual.panelColor),
      "--prayer-ink": visual.ink,
      "--frame-outer": background(visual.outer, "#ae995f"),
      "--frame-middle": background(visual.middle, "#8d7845"),
      "--frame-inner": background(visual.inner, visual.base),
    },
  };
}
