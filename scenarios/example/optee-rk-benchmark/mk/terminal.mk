-include mk/common.mk
PORT?=3456
DEV=/dev/ttyUSB0
BAUD_BL31=115200
BAUD=1500000
#***************************************************************************				 
#terminal
#***************************************************************************
terminal:
	telnet localhost 3456
m5term:
	$(GEM5_PATH)/util/term/m5term 3456
m5term2:
	$(GEM5_PATH)/util/term/m5term 3458
m5term_tee:
	$(GEM5_PATH)/util/term/m5term 3457
m5term_port:
	$(GEM5_PATH)/util/term/m5term $(PORT)

#FTDI
minicom_bl31:
	minicom -D $(DEV) -b $(BAUD_BL31)
minicom:
	minicom -D $(DEV) -b $(BAUD)

minicom_capture:
	minicom -D $(DEV) -b $(BAUD) -C minicom.log