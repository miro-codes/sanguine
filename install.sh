#!/bin/sh
# Installs Sanguine on Linux and macOS:
#
#   curl -fsSL https://raw.githubusercontent.com/miro-helmke/sanguine/main/install.sh | sh
#
# It fetches the program from the releases on GitHub, compares its checksum, and puts it into
# ~/.local/bin. Nothing needs administrator rights, and nothing else on your computer changes.
#
# SANGUINE_DIR      where to put the program instead
# SANGUINE_VERSION  which version to take, such as v0.1.0 (otherwise the newest)
set -eu

releases=https://github.com/miro-helmke/sanguine/releases
dir=${SANGUINE_DIR:-$HOME/.local/bin}

stop() {
    echo "Sanguine was not installed: $1" >&2
    exit 1
}

command -v curl >/dev/null || stop "this needs the program curl"

case "$(uname -s) $(uname -m)" in
"Linux x86_64")
    name=linux-x86_64
    # Processors from before about 2013 lack the instructions that make Sanguine fast.
    for feature in avx2 bmi2 fma movbe; do
        grep -qw "$feature" /proc/cpuinfo || name=linux-x86_64-compatible
    done
    ;;
"Linux aarch64" | "Linux arm64") name=linux-arm64 ;;
"Darwin arm64") name=macos-arm64 ;;
"Darwin x86_64")
    name=macos-x86_64
    # An Apple chip says it is an Intel chip when the terminal runs in translation.
    [ "$(sysctl -n sysctl.proc_translated 2>/dev/null)" != 1 ] || name=macos-arm64
    ;;
*) stop "there is no ready-made program for $(uname -s) on $(uname -m)" ;;
esac

if [ -n "${SANGUINE_VERSION:-}" ]; then
    from=$releases/download/$SANGUINE_VERSION
else
    from=$releases/latest/download
fi
file=sanguine-$name.tar.gz

temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
echo "Fetching $file ..."
curl -fsSL --retry 3 -o "$temp/$file" "$from/$file" || stop "could not fetch $from/$file"
curl -fsSL --retry 3 -o "$temp/SHA256SUMS" "$from/SHA256SUMS" || stop "could not fetch $from/SHA256SUMS"

cd "$temp"
if command -v sha256sum >/dev/null; then sum=$(sha256sum "$file"); else sum=$(shasum -a 256 "$file"); fi
grep -q "^${sum%% *}  $file\$" SHA256SUMS || stop "the file arrived damaged, please try again"

tar -xzf "$file"
mkdir -p "$dir"
cp sanguine "$dir/.sanguine-new"
if ! "$dir/.sanguine-new" --version >/dev/null 2>&1; then
    rm -f "$dir/.sanguine-new"
    stop "the program does not run on this computer. Please tell us at https://github.com/miro-helmke/sanguine/issues"
fi
mv -f "$dir/.sanguine-new" "$dir/sanguine"
echo "Installed $dir/sanguine"
echo

case ":$PATH:" in
*":$dir:"*) command=sanguine ;;
*)
    command=$dir/sanguine
    echo "To start it by its name alone, add this line to the settings file of your shell (~/.bashrc or ~/.zshrc):"
    echo "  export PATH=\"$dir:\$PATH\""
    echo
    ;;
esac
echo "Try it:"
echo "  $command a red fox in the snow"
