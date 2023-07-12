
TTY_DEV=/dev/ttyUSB0
BAUD=1500000


connect_uart:
	screen $(TTY_DEV) $(BAUD)