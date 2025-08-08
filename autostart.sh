#!/bin/bash

if ! pgrep -x "dbus-daemon" >/dev/null; then
	dbus-launch --exit-with-session &
fi

(sleep 2 && nohup picom --backend xrender --config ~/.config/picom/picom.conf >/dev/null 2>&1 &) &
