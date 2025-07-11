-include mk/common.mk
PORT?=3456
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