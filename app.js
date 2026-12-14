/**
 * ExamOrbit — Permanent Latest Release Resolver
 * Derived from https://github.com/DooarsPrajukti/Exam-Orbit/releases/tag/V1.0.2
 * Uses GitHub's version-independent `releases/latest` endpoints so future versions
 * (v1.0.3, v1.1.0, etc.) work automatically without updating links.
 * Source repository links are intentionally omitted from the public UI.
 */
const RELEASE_CONFIG = {
  owner: "DooarsPrajukti",
  repo: "Exam-Orbit",
  fallbackVersionLabel: "V1.0.2",
};

const LATEST_RELEASE_API = `https://api.github.com/repos/${RELEASE_CONFIG.owner}/${RELEASE_CONFIG.repo}/releases/latest`;
const ALL_RELEASES_API = `https://api.github.com/repos/${RELEASE_CONFIG.owner}/${RELEASE_CONFIG.repo}/releases?per_page=1`;
const LATEST_RELEASE_DOWNLOAD_PAGE = `https://github.com/${RELEASE_CONFIG.owner}/${RELEASE_CONFIG.repo}/releases/latest`;

function formatBytes(bytes) {
  if (!Number.isFinite(bytes) || bytes <= 0) return "Installer package";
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

function filterDownloadableAssets(assets) {
  if (!Array.isArray(assets)) return [];
  return assets.filter((asset) => {
    const name = String(asset.name || "").toLowerCase();
    return name && !name.endsWith(".blockmap") && !name.endsWith(".yml") && !name.endsWith(".yaml");
  });
}

function pickPrimaryAsset(assets) {
  if (!Array.isArray(assets) || assets.length === 0) return null;
  const preferredExt = [".exe", ".msi", ".zip", ".dmg", ".appimage", ".deb", ".tar.gz"];
  for (const ext of preferredExt) {
    const match = assets.find((asset) =>
      String(asset.name || "").toLowerCase().endsWith(ext)
    );
    if (match) return match;
  }
  return assets[0];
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
  title.textContent = "ExamOrbit Windows Installer (Latest Version)";

  const sub = document.createElement("span");
  sub.textContent = message;

  info.append(title, sub);

  const btn = document.createElement("a");
  btn.className = "btn btn-primary btn-sm";
  btn.href = LATEST_RELEASE_DOWNLOAD_PAGE;
  btn.target = "_blank";
  btn.rel = "noopener noreferrer";
  btn.textContent = "Download Latest Release";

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

  const tag = release.tag_name || RELEASE_CONFIG.fallbackVersionLabel;
  const title = release.name && release.name.trim() ? release.name.trim() : `ExamOrbit ${tag}`;
  const published = formatDate(release.published_at);

  if (heroVersionText) {
    heroVersionText.textContent = `Latest Version: ${tag}`;
  }
  if (releaseTitle) {
    releaseTitle.textContent = title;
  }
  if (releaseTagBadge) {
    releaseTagBadge.textContent = tag;
  }
  if (releaseMeta) {
    releaseMeta.textContent = published
      ? `Published on ${published} · Automatic latest-version link`
      : "Automatic latest-version installer link";
  }

  const assets = filterDownloadableAssets(release.assets);
  const primary = pickPrimaryAsset(assets);

  if (primary && heroPrimaryDownload && heroDownloadLabel) {
    heroPrimaryDownload.href = primary.browser_download_url;
    heroPrimaryDownload.setAttribute("rel", "noopener noreferrer");
    heroDownloadLabel.textContent = `Download ${tag} (${formatBytes(primary.size)})`;
  } else if (heroPrimaryDownload) {
    heroPrimaryDownload.href = LATEST_RELEASE_DOWNLOAD_PAGE;
    heroPrimaryDownload.setAttribute("target", "_blank");
    heroPrimaryDownload.setAttribute("rel", "noopener noreferrer");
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
        createFallbackAssetCard("Direct installer link for the latest published version.")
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
  const heroPrimaryDownload = document.getElementById("heroPrimaryDownload");
  const releaseTagBadge = document.getElementById("releaseTagBadge");
  const releaseMeta = document.getElementById("releaseMeta");
  const assetsContainer = document.getElementById("assetsContainer");
  const releaseNotesBox = document.getElementById("releaseNotesBox");

  if (heroVersionText) {
    heroVersionText.textContent = `Latest: ${RELEASE_CONFIG.fallbackVersionLabel}`;
  }
  if (heroPrimaryDownload) {
    heroPrimaryDownload.href = LATEST_RELEASE_DOWNLOAD_PAGE;
    heroPrimaryDownload.setAttribute("target", "_blank");
    heroPrimaryDownload.setAttribute("rel", "noopener noreferrer");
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
      createFallbackAssetCard("Always redirects directly to the newest published release.")
    );
  }
  if (releaseNotesBox) {
    releaseNotesBox.hidden = true;
  }
}

async function loadLatestRelease() {
  try {
    const response = await fetch(LATEST_RELEASE_API, {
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
      renderReleaseFallback("Click below to download the latest published installer.");
      return;
    }

    if (!response.ok) {
      renderReleaseFallback("Click below to download the latest published installer.");
      return;
    }

    const release = await response.json();
    renderRelease(release);
  } catch {
    renderReleaseFallback("Click below to download the latest published installer.");
  }
}

document.addEventListener("DOMContentLoaded", () => {
  initThemeToggle();
  initMobileMenu();
  initPreviewTabs();
  loadLatestRelease();
});
