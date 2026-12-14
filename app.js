/**
 * Exam-Orbit GitHub Pages configuration
 * Update `owner` and `repo` if your GitHub Releases are hosted in a different repository.
 */
const GITHUB_CONFIG = {
  owner: "DooarsPrajukti",
  repo: "Exam-Orbit",
  fallbackVersionLabel: "v1.0.0",
};

const REPO_URL = `https://github.com/${GITHUB_CONFIG.owner}/${GITHUB_CONFIG.repo}`;
const RELEASES_URL = `${REPO_URL}/releases`;
const LATEST_RELEASE_PAGE = `${REPO_URL}/releases/latest`;
const LATEST_RELEASE_API = `https://api.github.com/repos/${GITHUB_CONFIG.owner}/${GITHUB_CONFIG.repo}/releases/latest`;
const ALL_RELEASES_API = `https://api.github.com/repos/${GITHUB_CONFIG.owner}/${GITHUB_CONFIG.repo}/releases?per_page=1`;

function formatBytes(bytes) {
  if (!Number.isFinite(bytes) || bytes <= 0) return "Size unknown";
  const units = ["B", "KB", "MB", "GB"];
  const idx = Math.min(Math.floor(Math.log(bytes) / Math.log(1024)), units.length - 1);
  const value = bytes / 1024 ** idx;
  return `${value.toFixed(idx === 0 ? 0 : 1)} ${units[idx]}`;
}

function formatDate(isoString) {
  if (!isoString) return "";
  const date = new Date(isoString);
  if (Number.isNaN(date.getTime())) return "";
  return date.toLocaleDateString(undefined, {
    year: "numeric",
    month: "short",
    day: "numeric",
  });
}

function pickPrimaryAsset(assets) {
  if (!Array.isArray(assets) || assets.length === 0) return null;
  const preferredExt = [".exe", ".msi", ".dmg", ".appimage", ".deb", ".zip", ".tar.gz"];
  for (const ext of preferredExt) {
    const match = assets.find((asset) =>
      String(asset.name || "").toLowerCase().endsWith(ext)
    );
    if (match) return match;
  }
  return assets[0];
}

function syncRepoLinks() {
  const linkMap = [
    ["navGithubLink", REPO_URL],
    ["mobileGithubLink", REPO_URL],
    ["footerRepoLink", REPO_URL],
    ["allReleasesLink", RELEASES_URL],
    ["footerReleasesLink", LATEST_RELEASE_PAGE],
  ];
  for (const [id, href] of linkMap) {
    const el = document.getElementById(id);
    if (el) el.href = href;
  }
}

function initThemeToggle() {
  const root = document.documentElement;
  const toggleBtn = document.getElementById("themeToggle");
  const saved = localStorage.getItem("exam-orbit-theme");
  if (saved === "light" || saved === "dark") {
    root.setAttribute("data-theme", saved);
  }

  toggleBtn?.addEventListener("click", () => {
    const current = root.getAttribute("data-theme") === "light" ? "light" : "dark";
    const next = current === "dark" ? "light" : "dark";
    root.setAttribute("data-theme", next);
    localStorage.setItem("exam-orbit-theme", next);
  });
}

function initMobileMenu() {
  const btn = document.getElementById("mobileMenuBtn");
  const nav = document.getElementById("mobileNav");
  if (!btn || !nav) return;

  btn.addEventListener("click", () => {
    const isHidden = nav.hasAttribute("hidden");
    if (isHidden) {
      nav.removeAttribute("hidden");
      btn.setAttribute("aria-expanded", "true");
    } else {
      nav.setAttribute("hidden", "");
      btn.setAttribute("aria-expanded", "false");
    }
  });

  nav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      nav.setAttribute("hidden", "");
      btn.setAttribute("aria-expanded", "false");
    });
  });
}

function initPreviewTabs() {
  const tabs = document.querySelectorAll(".preview-tab");
  const panels = document.querySelectorAll(".preview-panel");

  tabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      const target = tab.getAttribute("data-preview");
      tabs.forEach((t) => {
        const active = t === tab;
        t.classList.toggle("active", active);
        t.setAttribute("aria-selected", String(active));
      });
      panels.forEach((panel) => {
        const match = panel.id === `panel-${target}`;
        panel.classList.toggle("active", match);
        if (match) {
          panel.removeAttribute("hidden");
        } else {
          panel.setAttribute("hidden", "");
        }
      });
    });
  });
}

function createFallbackAssetCard(message) {
  const wrapper = document.createElement("div");
  wrapper.className = "asset-item primary-asset";

  const info = document.createElement("div");
  info.className = "asset-info";

  const title = document.createElement("strong");
  title.textContent = "Download from GitHub Releases";

  const sub = document.createElement("span");
  sub.textContent = message;

  info.append(title, sub);

  const btn = document.createElement("a");
  btn.className = "btn btn-primary btn-sm";
  btn.href = LATEST_RELEASE_PAGE;
  btn.target = "_blank";
  btn.rel = "noopener noreferrer";
  btn.textContent = "Open Latest Release ↗";

  wrapper.append(info, btn);
  return wrapper;
}

function renderRelease(release) {
  const heroVersionText = document.getElementById("heroVersionText");
  const heroPrimaryDownload = document.getElementById("heroPrimaryDownload");
  const heroDownloadLabel = document.getElementById("heroDownloadLabel");
  const releaseTitle = document.getElementById("releaseTitle");
  const releaseTagBadge = document.getElementById("releaseTagBadge");
  const releaseMeta = document.getElementById("releaseMeta");
  const assetsContainer = document.getElementById("assetsContainer");
  const releaseNotesBox = document.getElementById("releaseNotesBox");
  const releaseNotesContent = document.getElementById("releaseNotesContent");

  const tag = release.tag_name || GITHUB_CONFIG.fallbackVersionLabel;
  const title = release.name && release.name.trim() ? release.name.trim() : `Exam-Orbit ${tag}`;
  const published = formatDate(release.published_at);

  if (heroVersionText) {
    heroVersionText.textContent = `Latest Release: ${tag}`;
  }
  if (releaseTitle) {
    releaseTitle.textContent = title;
  }
  if (releaseTagBadge) {
    releaseTagBadge.textContent = tag;
  }
  if (releaseMeta) {
    releaseMeta.textContent = published
      ? `Published on ${published} · Directly synced from GitHub Releases`
      : "Directly synced from GitHub Releases";
  }

  const assets = Array.isArray(release.assets) ? release.assets : [];
  const primary = pickPrimaryAsset(assets);

  if (primary && heroPrimaryDownload && heroDownloadLabel) {
    heroPrimaryDownload.href = primary.browser_download_url;
    heroPrimaryDownload.setAttribute("rel", "noopener noreferrer");
    heroDownloadLabel.textContent = `Download ${tag} (${formatBytes(primary.size)})`;
  }

  if (assetsContainer) {
    assetsContainer.innerHTML = "";
    if (assets.length > 0) {
      assets.forEach((asset) => {
        const isPrimary = primary && asset.id === primary.id;
        const item = document.createElement("div");
        item.className = `asset-item${isPrimary ? " primary-asset" : ""}`;

        const info = document.createElement("div");
        info.className = "asset-info";

        const nameEl = document.createElement("strong");
        nameEl.textContent = asset.name;

        const detailsEl = document.createElement("span");
        const count = Number.isFinite(asset.download_count)
          ? ` · ${asset.download_count.toLocaleString()} downloads`
          : "";
        detailsEl.textContent = `${formatBytes(asset.size)}${count}`;

        info.append(nameEl, detailsEl);

        const downloadBtn = document.createElement("a");
        downloadBtn.className = `btn ${isPrimary ? "btn-primary" : "btn-outline"} btn-sm`;
        downloadBtn.href = asset.browser_download_url;
        downloadBtn.setAttribute("rel", "noopener noreferrer");
        downloadBtn.textContent = isPrimary ? "Download Installer" : "Download";

        item.append(info, downloadBtn);
        assetsContainer.appendChild(item);
      });
    } else {
      assetsContainer.appendChild(
        createFallbackAssetCard(
          "Release found — view attached source archives or packages directly on GitHub."
        )
      );
    }
  }

  if (releaseNotesBox && releaseNotesContent) {
    const bodyText = (release.body || "").trim();
    if (bodyText) {
      releaseNotesContent.textContent = bodyText;
      releaseNotesBox.hidden = false;
    } else {
      releaseNotesBox.hidden = true;
    }
  }
}

function renderReleaseFallback(reason) {
  const heroVersionText = document.getElementById("heroVersionText");
  const releaseTagBadge = document.getElementById("releaseTagBadge");
  const releaseMeta = document.getElementById("releaseMeta");
  const assetsContainer = document.getElementById("assetsContainer");
  const releaseNotesBox = document.getElementById("releaseNotesBox");

  if (heroVersionText) {
    heroVersionText.textContent = `Build ${GITHUB_CONFIG.fallbackVersionLabel}`;
  }
  if (releaseTagBadge) {
    releaseTagBadge.textContent = "Latest";
  }
  if (releaseMeta) {
    releaseMeta.textContent = reason;
  }
  if (assetsContainer) {
    assetsContainer.innerHTML = "";
    assetsContainer.appendChild(
      createFallbackAssetCard(
        "Always redirects to the newest published version on GitHub."
      )
    );
  }
  if (releaseNotesBox) {
    releaseNotesBox.hidden = true;
  }
}

async function loadLatestRelease() {
  try {
    let response = await fetch(LATEST_RELEASE_API, {
      headers: { Accept: "application/vnd.github+json" },
    });

    if (response.status === 404) {
      const listResponse = await fetch(ALL_RELEASES_API, {
        headers: { Accept: "application/vnd.github+json" },
      });
      if (listResponse.ok) {
        const list = await listResponse.json();
        if (Array.isArray(list) && list.length > 0) {
          renderRelease(list[0]);
          return;
        }
      }
      renderReleaseFallback("Visit GitHub Releases to download the latest published build.");
      return;
    }

    if (!response.ok) {
      renderReleaseFallback("GitHub API temporarily unavailable — use the direct Releases link below.");
      return;
    }

    const release = await response.json();
    renderRelease(release);
  } catch {
    renderReleaseFallback("Open GitHub Releases directly to download the latest version.");
  }
}

document.addEventListener("DOMContentLoaded", () => {
  syncRepoLinks();
  initThemeToggle();
  initMobileMenu();
  initPreviewTabs();
  loadLatestRelease();
});
