// The home page: the list of days, the button that goes on where you stopped, and the plan that grows.
(function () {
  const { phases, days } = window.COURSE;
  const { isDone, escape } = window.Shared;
  const inline = (text) => escape(text).replace(/`([^`]+)`/g, "<code>$1</code>");

  const doneIn = (list) => list.filter((d) => isDone(d.day)).length;
  const next = days.find((d) => !isDone(d.day));
  const start = next ? next.phase : 8;

  document.getElementById("days").innerHTML = phases.map((p) => `
    <details class="phase" id="phase-${p.phase}"${p.phase === start ? " open" : ""}>
      <summary><span class="wrap"><h2>${p.phase}. ${escape(p.title)}</h2><span>Days ${p.first} to ${p.last}</span>
        <span>${doneIn(days.filter((d) => d.phase === p.phase))} of ${p.last - p.first + 1} done</span></span></summary>
      <div class="wrap"><div class="about"><p>You learn ${inline(p.learn)}.</p><p>It ends with ${inline(p.ends)}.</p>
        <p><a href="day.html?doc=${p.dir}/README.md">About this phase</a></p></div>
      <ol class="days">${days.filter((d) => d.phase === p.phase).map((d) => `
        <li><span class="n">${d.day}</span><a href="day.html?d=${d.day}">${escape(d.title)}</a>
          ${isDone(d.day) ? '<span class="ok">Done</span>' : "<span></span>"}<span class="what">${inline(d.teaches)}</span></li>`).join("")}
      </ol></div></details>`).join("");

  function openAsked() {   // a link to #phase-3 opens Phase 3
    const asked = /^#phase-\d$/.test(location.hash) && document.querySelector(location.hash);
    if (!asked) return;
    asked.open = true;
    asked.scrollIntoView();
  }
  addEventListener("hashchange", openAsked);
  openAsked();

  const done = doneIn(days);
  const go = document.getElementById("go");
  if (done) {
    go.textContent = next ? `Go on with Day ${next.day}` : "Read the last day again";
    go.href = `day.html?d=${next ? next.day : days.length}`;
    document.getElementById("sofar").textContent = `${done} of ${days.length} days done.`;
  }

  const says = [
    "One server with one page, and you can find your way around it.",
    "The server starts the shop by itself, and backs it up every night.",
    "You know every step between a customer and the server, and the firewall decides who may knock.",
    "Two web servers behind one door, with HTTPS. One can die, and nobody notices.",
    "All orders are in one database with a second copy, and something watches over it all.",
    "Nobody sets up a server by hand any more. One command builds them all from files in Git.",
    "Push new code. It's tested, packed, put in place, and taken back if it's bad.",
    "The same shop in a cluster that replaces what dies. And a second shop, built by you alone.",
  ];
  const steps = document.getElementById("steps");
  const end = document.getElementById("end");
  function show(n) {
    for (const part of document.querySelectorAll("#plan [data-from]")) {
      const from = Number(part.dataset.from);
      const over = Number(part.dataset.to || 8) < n;   // data-to: the last phase it's true for
      part.classList.toggle("off", over || (from > n && "to" in part.dataset));
      part.classList.toggle("later", from > n && !("to" in part.dataset));
      part.classList.toggle("new", from === n);
      part.setAttribute("aria-hidden", String(over || from > n));
    }
    const added = document.querySelector("#plan .new").getBoundingClientRect();   // on a phone, scroll the plan to what's new
    const frame = document.querySelector(".frame");
    frame.scrollLeft += added.left + added.width / 2 - frame.getBoundingClientRect().left - frame.clientWidth / 2;
    steps.elements[n - 1].checked = true;
    end.textContent = n === 8 ? "Back to Phase 1" : "See where you'll end up";
    document.getElementById("says").innerHTML = `<b>After Phase ${n}, Day ${phases[n - 1].last}.</b> ${says[n - 1]}`;
  }
  end.addEventListener("click", () => show(end.textContent.startsWith("Back") ? 1 : 8));
  steps.addEventListener("change", (event) => show(Number(event.target.value)));
  show(start);
})();
