/* esport-lol.com — live.js (i18n FR/DE)
   Recharge /live.json toutes les 60s et rend :
   #live-countdown : compte à rebours vers le prochain match
   #live-matches   : liste des matchs (direct + à venir)
   #live-results   : matchs terminés (résultats)
   Aucune donnée inventée : si absent, on affiche « — ».
*/
(function () {
  var LIVE_URL = "/live.json";
  var POLL_MS = 60000;
  var state = null;
  var activeStage = "swiss";

  var LANG = ((document.documentElement.getAttribute("lang") || "fr").split("-")[0] || "fr").toLowerCase();
  var I18N = {
    fr: {
      live: "En direct", finished: "Terminé", upcoming: "À venir",
      planningSoon: "Planning à venir", matchImminent: "Match imminent",
      noMatches: "Aucun match programmé.", noResults: "Aucun résultat pour cette phase.",
      eliminated: "éliminé", standings: "Classement", team: "Équipe",
      wins: "V", losses: "D", record: "Bilan",
      standingsPending: "Le classement sera disponible dès les premiers résultats des Worlds 2026.",
      noStandings: "Aucun classement pour cette phase.",
      livePrefix: "En direct : ", watchLive: "▶ Regarder en direct", loadStream: "Charger le stream",
      matchTonight: "Le match du soir", matchLive: "Le match en direct", finalStage: "Phase finale",
      betOn: "Parier sur", betNow: "Parier en direct",
      dayUnit: "j", locale: "fr-FR", tz: "Europe/Paris"
    },
    de: {
      live: "Live", finished: "Beendet", upcoming: "Anstehend",
      planningSoon: "Spielplan folgt", matchImminent: "Spiel beginnt gleich",
      noMatches: "Keine Spiele angesetzt.", noResults: "Keine Ergebnisse für diese Phase.",
      eliminated: "ausgeschieden", standings: "Tabelle", team: "Team",
      wins: "S", losses: "N", record: "Bilanz",
      standingsPending: "Die Tabelle wird verfügbar, sobald die ersten Ergebnisse der Worlds 2026 vorliegen.",
      noStandings: "Keine Tabelle für diese Phase.",
      livePrefix: "Live: ", watchLive: "▶ Live ansehen", loadStream: "Stream laden",
      matchTonight: "Das Top-Spiel", matchLive: "Das Live-Spiel", finalStage: "Finalphase",
      betOn: "Wetten auf", betNow: "Jetzt wetten",
      dayUnit: "T", locale: "de-DE", tz: "Europe/Berlin"
    }
  };
  function t(k) { return (I18N[LANG] && I18N[LANG][k]) || I18N.fr[k] || k; }

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function fmtTime(iso) {
    if (!iso) return "";
    var d = new Date(iso);
    try {
      return new Intl.DateTimeFormat(t("locale"), {
        weekday: "short", day: "numeric", month: "short",
        hour: "2-digit", minute: "2-digit", timeZone: t("tz")
      }).format(d);
    } catch (e) { return iso; }
  }

  function allMatches() {
    var out = [];
    if (state) state.stages.forEach(function (st) { st.matches.forEach(function (m) { out.push(m); }); });
    return out;
  }

  function isReal(m) {
    return m.teams.some(function (t) { return t.code && t.code !== "TBD"; });
  }

  function matchStage(m) {
    if (!state || !state.stages) return null;
    for (var i = 0; i < state.stages.length; i++) {
      var st = state.stages[i];
      for (var j = 0; j < st.matches.length; j++) {
        if (st.matches[j].id === m.id) return st.slug;
      }
    }
    return null;
  }

  function initStageToggle() {
    document.querySelectorAll(".stage-toggle").forEach(function (toggle) {
      var btns = toggle.querySelectorAll(".stage-btn");
      btns.forEach(function (btn) {
        btn.addEventListener("click", function () {
          activeStage = btn.getAttribute("data-stage");
          btns.forEach(function (b) { b.classList.toggle("active", b === btn); });
          render();
        });
      });
    });
  }

  function badge(m) {
    if (m.state === "inProgress") return '<span class="badge badge-live">' + t("live") + '</span>';
    if (m.state === "completed") return '<span class="badge badge-soon">' + t("finished") + '</span>';
    return '<span class="badge badge-soon">' + t("upcoming") + '</span>';
  }

  function score(m) {
    if (m.state === "unstarted") return '<span class="vs">VS</span>';
    var a = m.teams[0], b = m.teams[1];
    return '<span class="score">' + (a.gameWins) + ' – ' + (b.gameWins) + '</span>';
  }

  function crest(t, cls) {
    var u = t && t.image;
    if (u) {
      u = String(u).replace(/^http:\/\//i, "https://");
      return '<img class="' + cls + '" src="' + esc(u) + '" alt="' + esc(t.code || "") + '" loading="lazy" referrerpolicy="no-referrer">';
    }
    return '<span class="' + cls + '">' + esc(t.code || "?") + '</span>';
  }

  function matchCard(m) {
    var a = m.teams[0], b = m.teams[1];
    return '<div class="match-card">' +
      '<div class="match-meta">' + badge(m) + '<span class="match-time">' + esc(fmtTime(m.startTime)) + '</span></div>' +
      '<div class="match-row">' +
        '<div class="team">' + crest(a, "team-crest") + '<span class="team-name">' + esc(a.name || "") + '</span></div>' +
        '<div class="match-vs">' + score(m) + '</div>' +
        '<div class="team team-right"><span class="team-name">' + esc(b.name || "") + '</span>' + crest(b, "team-crest") + '</div>' +
      '</div></div>';
  }

  function renderCountdown() {
    var el = document.getElementById("live-countdown");
    if (!el) return;
    var next = state && state.next_match;
    if (!next || !next.startTime) { el.textContent = t("planningSoon"); return; }
    var t2 = new Date(next.startTime).getTime() - Date.now();
    if (t2 <= 0) {
      el.textContent = next.state === "inProgress" ? t("live") : t("matchImminent");
      return;
    }
    var d = Math.floor(t2 / 86400000);
    var h = Math.floor((t2 % 86400000) / 3600000);
    var m = Math.floor((t2 % 3600000) / 60000);
    var s = Math.floor((t2 % 60000) / 1000);
    var parts = [];
    if (d > 0) parts.push(d + t("dayUnit"));
    parts.push((h < 10 ? "0" : "") + h + ":" + (m < 10 ? "0" : "") + m + ":" + (s < 10 ? "0" : "") + s);
    el.textContent = parts.join(" ");
  }

  function renderMatches() {
    var el = document.getElementById("live-matches");
    if (!el) return;
    var now = Date.now();
    var ms = allMatches().filter(isReal).filter(function (m) {
      if (m.state === "inProgress") return true;
      if (m.state === "unstarted") return new Date(m.startTime).getTime() >= now;
      return false;
    }).sort(function (a, b) {
      return new Date(a.startTime).getTime() - new Date(b.startTime).getTime();
    });
    el.innerHTML = ms.slice(0, 6).map(matchCard).join("") || '<p class="muted">' + t("noMatches") + '</p>';
  }

  function renderResults() {
    var el = document.getElementById("live-results");
    if (!el) return;
    var done = (state.results && state.results.length)
      ? state.results
      : allMatches().filter(isReal).filter(function (m) { return m.state === "completed"; });
    done = done.filter(function (m) { return matchStage(m) === activeStage; });
    if (!done.length) { el.innerHTML = '<p class="muted">' + t("noResults") + '</p>'; return; }
    el.innerHTML = done.map(matchCard).join("");
  }

  function standingsGroup(st) {
    var rows = st.teams.map(function (t, i) {
      var w = t.wins == null ? "–" : t.wins;
      var l = t.losses == null ? "–" : t.losses;
      var bilan = (w === "–" || l === "–") ? "–" : (w + "-" + l);
      var elim = t.eliminated ? ' <span class="s-elim">' + t("eliminated") + '</span>' : '';
      return '<tr>' +
        '<td class="s-rank">' + (i + 1) + '</td>' +
        '<td class="s-team">' + crest(t, "s-crest") + '<span class="s-name">' + esc(t.name || "") + elim + '</span></td>' +
        '<td class="s-num">' + w + '</td>' +
        '<td class="s-num">' + l + '</td>' +
        '<td class="s-num s-bilan">' + bilan + '</td>' +
        '</tr>';
    }).join("");
    return '<div class="standings-group">' +
      '<h3 class="standings-title">' + esc(st.title || st.stage_name || t("standings")) + '</h3>' +
      '<div class="standings-scroll"><table class="standings-table"><thead><tr>' +
      '<th class="s-rank">#</th><th class="s-team">' + t("team") + '</th>' +
      '<th class="s-num">' + t("wins") + '</th><th class="s-num">' + t("losses") + '</th><th class="s-num">' + t("record") + '</th>' +
      '</tr></thead><tbody>' + rows + '</tbody></table></div></div>';
  }

  function renderStandings() {
    var el = document.getElementById("live-standings");
    if (!el) return;
    var sts = state && state.standings;
    if (!sts || !sts.length) {
      el.innerHTML = '<p class="muted">' + t("standingsPending") + '</p>';
      return;
    }
    var filtered = sts.filter(function (s) { return s.stage === activeStage; });
    if (!filtered.length) { el.innerHTML = '<p class="muted">' + t("noStandings") + '</p>'; return; }
    el.innerHTML = filtered.map(standingsGroup).join("");
  }

  function resolveActiveStage() {
    // Page avec sélecteur de phase (résultat/classement) : le bouton actif pilote.
    var btn = document.querySelector(".stage-toggle .stage-btn.active");
    if (btn) return btn.getAttribute("data-stage");
    // Sinon (home…) : phase en cours = dernière phase avec des matchs non terminés.
    if (state && state.stages && state.stages.length) {
      for (var i = state.stages.length - 1; i >= 0; i--) {
        var st = state.stages[i];
        if (st.matches && st.matches.some(function (m) { return m.state !== "completed"; })) {
          return st.slug;
        }
      }
      return state.stages[state.stages.length - 1].slug;
    }
    return activeStage;
  }

  function nextKnockoutMatch() {
    if (!state || !state.stages) return null;
    var inProg = null, upcoming = null;
    state.stages.forEach(function (st) {
      if (st.slug !== "knockouts") return;
      (st.matches || []).forEach(function (m) {
        var codes = (m.teams || []).map(function (t) { return t.code; });
        var real = codes.length === 2 && codes.every(function (c) { return c && c !== "TBD"; });
        if (!real) return;
        if (m.state === "inProgress") { if (!inProg) inProg = m; }
        else if (m.state === "unstarted") { if (!upcoming) upcoming = m; }
      });
    });
    return inProg || upcoming || null;
  }

  function renderMatchNight() {
    var el = document.getElementById("match-night");
    if (!el) return;
    var m = nextKnockoutMatch();
    if (!m) { el.hidden = true; return; }
    el.hidden = false;
    var a = m.teams[0], b = m.teams[1];
    var live = m.state === "inProgress";
    var label = live ? t("matchLive") : t("matchTonight");
    var cta = live ? t("betNow") : t("betOn") + " " + (a.code || "?") + " vs " + (b.code || "?");
    el.innerHTML =
      '<span class="match-night-eyebrow">🔥 ' + label + ' · ' + t("finalStage") + '</span>' +
      '<div class="match-night-vs">' +
        '<span class="mn-team">' + crest(a, "mn-crest") + ' ' + esc(a.code || "") + '</span>' +
        '<span class="mn-time">' + (live ? '· ' + t("live") : '· ' + esc(fmtTime(m.startTime))) + '</span>' +
        '<span class="mn-team">' + esc(b.code || "") + ' ' + crest(b, "mn-crest") + '</span>' +
      '</div>' +
      '<a class="cta-btn" href="/go/lol" rel="nofollow sponsored noopener" target="_blank">' + cta + ' <span class="cta-arrow">→</span></a>';
  }

  function render() {
    activeStage = resolveActiveStage();
    renderCountdown();
    renderMatches();
    renderResults();
    renderStandings();
    renderMatchNight();
    updateOtpBanner();
  }

  function load() {
    fetch(LIVE_URL, { cache: "no-store" })
      .then(function (r) { return r.json(); })
      .then(function (d) { state = d; render(); })
      .catch(function () { setTimeout(load, 5000); });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", function () { initStageToggle(); initStreamFacades(); load(); });
  else { initStageToggle(); initStreamFacades(); load(); }
  setInterval(load, POLL_MS);
  setInterval(renderCountdown, 1000);

  function updateOtpBanner() {
    var banner = document.getElementById("otp-banner");
    if (!banner) return;
    var liveMatch = null;
    if (state) {
      var ms = allMatches().filter(isReal).filter(function (m) {
        return m.state === "inProgress";
      });
      liveMatch = ms[0] || null;
    }
    var sub = document.getElementById("otp-banner-sub");
    var cta = document.getElementById("otp-banner-cta");
    if (liveMatch) {
      banner.hidden = false;
      var a = liveMatch.teams[0], b = liveMatch.teams[1];
      var aw = a.gameWins != null ? a.gameWins : 0;
      var bw = b.gameWins != null ? b.gameWins : 0;
      if (sub) sub.textContent = t("livePrefix") + (a.code || "?") + " " + aw + " – " + bw + " " + (b.code || "?");
      if (cta) { cta.textContent = t("watchLive"); cta.href = LANG === "de" ? "/de/" : "/"; }
    } else {
      banner.hidden = true;
    }
  }

  // Click-to-load pour les embeds Twitch (RGPD + perf) : façade cliquable.
  function initStreamFacades() {
    document.querySelectorAll(".stream-frame iframe").forEach(function (iframe) {
      var src = iframe.getAttribute("src");
      if (!src) return;
      iframe.removeAttribute("src");
      iframe.setAttribute("data-src", src);
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "stream-facade";
      btn.setAttribute("aria-label", t("loadStream"));
      btn.innerHTML = '<span class="stream-facade-play">▶</span><span class="stream-facade-txt">' + t("loadStream") + '</span>';
      iframe.parentElement.appendChild(btn);
      btn.addEventListener("click", function () {
        iframe.setAttribute("src", iframe.getAttribute("data-src"));
        btn.remove();
      });
    });
  }

  var otpBanner = document.getElementById("otp-banner");
  var otpPlayer = document.getElementById("otp-player");
  if (otpBanner && otpPlayer) {
    var otpLoaded = false;
    function toggleOtpPlayer() {
      if (!otpLoaded) {
        otpPlayer.querySelector(".otp-player-inner").innerHTML =
          '<iframe src="https://player.twitch.tv/?channel=otplol_&parent=esport-lol.com&parent=www.esport-lol.com" ' +
          'width="100%" height="360" allow="autoplay; fullscreen" allowfullscreen></iframe>';
        otpLoaded = true;
      }
      var hidden = otpPlayer.hidden;
      otpPlayer.hidden = !hidden;
      otpBanner.setAttribute("aria-expanded", hidden ? "true" : "false");
    }
    otpBanner.addEventListener("click", toggleOtpPlayer);
    otpBanner.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggleOtpPlayer(); }
    });
  }

  var twBtn = document.getElementById("twitch-load");
  if (twBtn) {
    twBtn.addEventListener("click", function () {
      var host = document.getElementById("twitch-player");
      host.innerHTML = '<iframe src="https://player.twitch.tv/?channel=otplol_&parent=esport-lol.com&parent=www.esport-lol.com" width="100%" height="360" allow="autoplay; fullscreen" allowfullscreen></iframe>';
      twBtn.style.display = "none";
    });
  }
})();
