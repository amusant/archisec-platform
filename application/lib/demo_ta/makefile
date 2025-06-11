-include mk/common.mk

all: $(TARGET_HOST) $(TARGET_HOST_SE) $(TARGET_HOST_TA)

$(TARGET_HOST):
	make -f mk/host.mk

$(TARGET_HOST_SE):
	make -f mk/host_ta.mk

$(TARGET_HOST_TA):
	make -f mk/host_ta.mk