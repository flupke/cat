const $ = (selector) => document.querySelector(selector);
const { clips, stride } = archive;
const player = $("#player");
const video = $("video");
const seek = $("#seek");
const repo = "https://github.com/flupke/cat/";
const chapters = [
  [0, "Meet Pepper"],
  [160, "Weight transfer & toe-off"],
  [384, "Skeleton & muscles"],
  [704, "A moving cross section"],
  [1088, "Tracking the skin"],
  [1216, "The fold at frame 37"],
];
const clock = (seconds) =>
  Math.floor(seconds / 60) +
  ":" +
  String(Math.floor(seconds % 60)).padStart(2, "0");
let selected = null;
let idleTimer;

function wake() {
  player.classList.remove("idle");
  clearTimeout(idleTimer);
  if (!video.paused || video.currentTime > 0)
    idleTimer = setTimeout(() => player.classList.add("idle"), 2200);
}
function icon(button, name, label) {
  $(button + " use").setAttribute("href", "#" + name);
  $(button).setAttribute("aria-label", label);
}
function play() {
  video.play().catch((error) => {
    if (error.name === "NotAllowedError") wake();
    else if (error.name !== "AbortError") $("#error").hidden = false;
  });
}
function toggle() {
  if (video.paused) play();
  else video.pause();
}
function sync() {
  wake();
  $("#big").hidden = !video.paused || video.currentTime > 0;
  icon(
    "#toggle",
    video.paused ? "play" : "pause",
    video.paused ? "Play" : "Pause",
  );
}
function progress(range) {
  const ratio =
    (range.valueAsNumber - Number(range.min)) / (range.max - range.min);
  range.style.setProperty("--progress", ratio * 100 + "%");
}
function updateTime() {
  const time = video.currentTime;
  seek.value = time;
  progress(seek);
  $("#current").textContent = clock(time);
  seek.setAttribute("aria-valuetext", clock(time));
  if (selected) return;
  const active = chapters.findLastIndex(
    ([frame]) => time * 24 >= frame - 0.001,
  );
  [...$("#chapters").children].forEach((button, i) =>
    i === active
      ? button.setAttribute("aria-current", "true")
      : button.removeAttribute("aria-current"),
  );
}
function step(n) {
  video.pause();
  const fps = selected?.category === "References" ? 29.97 : 24;
  const frame = Math.floor(video.currentTime * fps + 0.001) + n;
  video.currentTime = Math.max(
    0,
    Math.min(Number(seek.max), (frame + 0.1) / fps),
  );
}
function fullscreen() {
  if (document.fullscreenElement) document.exitFullscreen();
  else if (player.requestFullscreen) player.requestFullscreen();
  else video.webkitEnterFullscreen?.();
}
chapters.forEach(([frame, title]) => {
  const button = document.createElement("button");
  button.innerHTML = `<span>${clock(Math.round(frame / 24))}</span>${title}<svg aria-hidden="true"><use href="#wave"/></svg>`;
  button.onclick = () => {
    video.currentTime = frame / 24;
    play();
  };
  $("#chapters").append(button);
});
video.controls = false;
$("#controls").hidden = false;
$("#toggle").onclick = $("#big").onclick = video.onclick = toggle;
video.onplay = video.onpause = sync;
video.ontimeupdate = updateTime;
video.onseeked = sync;
video.onerror = () => ($("#error").hidden = false);
video.onloadedmetadata = () => {
  seek.max = video.duration;
  $("#total").textContent = clock(video.duration);
  video.playbackRate = Number($("#speed").value);
  updateTime();
};
seek.oninput = () => {
  video.currentTime = seek.valueAsNumber;
  progress(seek);
};
$("#volume").onclick = () => {
  video.muted = !video.muted;
  icon(
    "#volume",
    video.muted ? "muted" : "sound",
    video.muted ? "Unmute" : "Mute",
  );
};
$("#speed").onchange = (e) => (video.playbackRate = Number(e.target.value));
$("#repeat").onclick = () => {
  video.loop = !video.loop;
  $("#repeat").setAttribute("aria-pressed", video.loop);
};
$("#prev").onclick = () => step(-1);
$("#next").onclick = () => step(1);
$("#full").onclick = fullscreen;
player.onpointermove = player.onpointerdown = player.onfocusin = wake;
player.onkeydown = (event) => {
  if (event.target.matches("input,select,button")) return;
  const action = {
    " ": toggle,
    k: toggle,
    f: fullscreen,
    m: () => $("#volume").click(),
    ",": () => step(-1),
    ".": () => step(1),
    ArrowLeft: () => (video.currentTime = Math.max(0, video.currentTime - 5)),
    ArrowRight: () => (video.currentTime += 5),
  }[event.key];
  if (action) {
    event.preventDefault();
    action();
    wake();
  }
};

let category = "All";
let limit = 8;
const search = $(".search input");
function render() {
  const text = search.value.trim().toLowerCase();
  const results = clips.filter(
    (clip) =>
      (category === "All" || clip.category === category) &&
      [clip.title, clip.category, clip.description, clip.id]
        .join(" ")
        .toLowerCase()
        .includes(text),
  );
  $("#count").textContent =
    results.length + (results.length === 1 ? " clip" : " clips");
  $("#grid").replaceChildren(
    ...results.slice(0, limit).map((clip) => {
      const button = document.createElement("button");
      button.className = "clip";
      button.innerHTML = `<span class="thumb">
      <img loading="lazy" src="images/${clip.id}.webp" alt="">
      <span class="mini"><svg><use href="#play"/></svg></span>
      <span class="duration">${clock(Math.round(clip.duration))}</span>
    </span><span class="category">${clip.category}</span>${clip.title}`;
      if (clip === selected) button.setAttribute("aria-current", "true");
      button.onclick = () => openVideo(clip);
      return button;
    }),
  );
  $("#more").hidden = limit >= results.length;
  $("#empty").hidden = Boolean(results.length);
}
function filter(topic) {
  category = topic;
  limit = 8;
  for (const button of $(".filters").children) {
    button.setAttribute("aria-pressed", button.textContent === category);
  }
  render();
}
for (const topic of ["All", ...new Set(clips.map((c) => c.category))]) {
  const button = document.createElement("button");
  button.textContent = topic;
  button.onclick = () => filter(topic);
  $(".filters").append(button);
}
search.oninput = () => filter(category);
$("#empty button").onclick = () => {
  search.value = "";
  filter("All");
};
$("#more").onclick = () => {
  const first = limit;
  limit += 8;
  render();
  $("#grid").children[first].focus({ preventScroll: true });
};

function openVideo(clip, autoplay = true) {
  selected = clip;
  $("#error").hidden = true;
  $("#main-info").hidden = Boolean(clip);
  $("#clip-info").hidden = !clip;
  const name = clip?.id ?? "Inside-Pepper";
  if (clip) {
    $("#clip-info h2").textContent = clip.title;
    $("#clip-info p").textContent = clip.description;
    const spec =
      clip.category === "References" ? "125 fps capture" : "1080p · 24 fps";
    $("#clip-info .meta").textContent = clip.category + " · " + spec;
    $("#clip-info .notes").href =
      repo + "blob/main/tickets/done/" + clip.notes + ".md";
  }
  const folder = clip ? "tickets/done/" + clip.notes.split("/")[0] : "media";
  $("#original").href =
    repo + "raw/refs/heads/main/" + folder + "/" + name + ".mp4";
  video.setAttribute("aria-label", clip?.title ?? "Inside Pepper");
  video.poster = "images/" + (clip?.id ?? "cover") + ".webp";
  video.src = "video/" + name + ".mp4";
  seek.max = clip?.duration ?? 1664 / 24;
  $("#total").textContent = clock(Number(seek.max));
  sync();
  updateTime();
  render();
  if (autoplay) {
    history.pushState(null, "", clip ? "#watch/" + clip.id : "#film");
    window.scrollTo(0, 0);
    player.focus({ preventScroll: true });
    play();
  }
}
function route() {
  const hash = location.hash;
  const clip = clips.find((item) => hash === "#watch/" + item.id) ?? null;
  if (hash === "#film" || clip || !hash) {
    if (selected !== clip) openVideo(clip, false);
    if (clip) window.scrollTo(0, 0);
  }
}
$(".back").onclick = () => openVideo(null);
window.addEventListener("hashchange", route);
filter("All");
openVideo(
  clips.find((item) => location.hash === "#watch/" + item.id) ?? null,
  false,
);

function markSection() {
  const section =
    $("#lab").getBoundingClientRect().top < innerHeight * 0.4
      ? "#lab"
      : $("#research").getBoundingClientRect().top < innerHeight * 0.4
        ? "#research"
        : "#film";
  for (const link of document.querySelectorAll("nav a")) {
    if (link.hash === section) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}
window.addEventListener("scroll", markSection, { passive: true });
markSection();

const frame = $("#frame");
function drawFrame() {
  const index = frame.valueAsNumber - 27;
  $("#pose").textContent = frame.value;
  $("#before").textContent = stride.original[index].toFixed(2) + "%";
  $("#after").textContent = stride.sliding[index].toFixed(2) + "%";
  $("#travel").textContent = stride.mm[index].toFixed(1) + " mm";
  $("#comparison").src = "images/" + frame.value + ".webp";
  $("#cursor").setAttribute("transform", "translate(" + index * 20 + " 0)");
  progress(frame);
}
function points(values) {
  return values.map((value, i) => [i * 20, 160 - value].join(",")).join(" ");
}
$("#old").setAttribute("points", points(stride.original));
$("#new").setAttribute("points", points(stride.sliding));
frame.oninput = drawFrame;
drawFrame();
