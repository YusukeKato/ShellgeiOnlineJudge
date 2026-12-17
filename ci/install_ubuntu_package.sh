#!/usr/bin/env bash
# runner に同居する外部リポジトリを参照せず、Ubuntu の署名付き配布元だけを使う。
set -euo pipefail

case "${1:-}" in
  ca-certificates) packages=(--only-upgrade ca-certificates) ;;
  dbus-user-session) packages=(dbus-user-session) ;;
  *) exit 2 ;;
esac

sources=/etc/apt/sources.list.d/ubuntu.sources
sudo test -s "$sources"
options=(-o "Dir::Etc::sourcelist=$sources" -o Dir::Etc::sourceparts=-)
# 他のステップが使う既存の索引は削除しない。Ubuntu の取得失敗時は処理を止める。
sudo apt-get "${options[@]}" --no-list-cleanup --error-on=any update
sudo apt-get "${options[@]}" install -y "${packages[@]}"
