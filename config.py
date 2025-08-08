from libqtile import layout, bar, widget, hook
from libqtile.config import Key, Screen
from libqtile.lazy   import lazy
from libqtile import layout

from subprocess import Popen
from os import system as execute

terminal = 'kitty'
feh = 'feh'


# locations for scripts / items. . .
background_img    = '~/Pictures/Desktop/greece.png'
autostart_script  = '~/.config/qtile/autostart.sh'
picom_conf        = '~/.config/picom/picom.conf'

# Commands . . .
set_background_image = f'feh --bg-scale {background_img} &'
run_picom = f'nohup picom --backend xrender --config {picom_conf} >dev/null/ 2>&1 &'
run_autostart = f'bash {autostart_script} &'


# Buttons
MOD  = 'mod4' # Windows start button
ALT  = 'mod1'
RTN  = 'Return'
CTRL = 'control'
_L = 'Left'
_R = 'Right'
_U = 'Up'
_D = 'Down'

# key binds . . .
keys = [
	Key([MOD], RTN, lazy.spawn(terminal)),
	Key([MOD], 'q', lazy.window.kill()),
	Key([MOD, CTRL], 'r', lazy.restart()),
	Key([MOD, CTRL], 'q', lazy.shutdown()),

	Key([CTRL], _L, lazy.layout.left()),
	Key([CTRL], _R, lazy.layout.right()),
	Key([CTRL], _U, lazy.layout.up()),
	Key([CTRL], _D, lazy.layout.down()),

	Key([CTRL, ALT], _L, lazy.layout.shuffle_left()),
	Key([CTRL, ALT], _R, lazy.layout.shuffle_right()),
	Key([CTRL, ALT], _U, lazy.layout.shuffle_up()),
	Key([CTRL, ALT], _D, lazy.layout.shuffle_down())
]

# Run as Qtile starts
@lazy.function
def autostart(qtile):
	execute(set_background_image)
	execute(run_picom)
	execute(run_autostart)

@hook.subscribe.startup_once
def start():
	execute(set_background_image)
	execute(run_picom)
	execute(run_autostart)



screens = [
	Screen(top=bar.Bar([
		widget.GroupBox(),
		widget.Prompt(),
		widget.Clock(format = '%d-%m-%Y %a %H:%M'),
	], 24))
]



border_width  = 2
border_focus  = '#dd11dd'
border_normal = '#0099bb'

layouts = [
	layout.MonadTall(
		border_width=border_width,
		border_focus=border_focus,
		border_normal=border_normal,
		single_border_width=0
	),

	layout.Max(),

	layout.Stack(
		num_stacks=2,
		border_width=border_width,
		border_focus=border_focus
	)
]


