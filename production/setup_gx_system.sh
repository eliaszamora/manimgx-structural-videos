#!/usr/bin/env bash
mkdir -p "${GX_LOG_DIR:-cordova_build}"
set -euo pipefail
exec > >(tee -a ${GX_LOG_DIR:-cordova_build}/system-deps.log) 2>&1
cat /etc/os-release
packages=(ffmpeg espeak-ng libsndfile1 fonts-noto-core libvulkan1 mesa-vulkan-drivers libegl1 libgl1)
missing=()
for pkg in "${packages[@]}"; do
  if [ "$(dpkg-query -W -f='${Status}' "$pkg" 2>/dev/null || true)" = 'install ok installed' ]; then
    echo "Already installed: $pkg"
  else
    missing+=("$pkg")
  fi
done
if [ "${#missing[@]}" -gt 0 ]; then
  echo "Missing packages: ${missing[*]}"
  opts=(-o Acquire::Retries=1 -o Acquire::http::Timeout=20 -o Acquire::https::Timeout=20 -o DPkg::Lock::Timeout=20)
  if ! sudo timeout --kill-after=5s 90s apt-get "${opts[@]}" install -y --no-install-recommends "${missing[@]}"; then
    echo "Cached package installation failed; refreshing indexes once"
    sudo timeout --kill-after=5s 90s apt-get "${opts[@]}" update
    sudo timeout --kill-after=5s 90s apt-get "${opts[@]}" install -y --no-install-recommends "${missing[@]}"
  fi
else
  echo 'All required packages present; skipping apt entirely'
fi
command -v ffmpeg
command -v ffprobe
command -v espeak-ng
ffmpeg -version | sed -n '1p'
espeak-ng --version
