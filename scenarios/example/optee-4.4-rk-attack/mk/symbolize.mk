-include mk/common.mk
-include mk/gcc.mk
TA_UUID=$(HOST_TA_UUID)

SYMBOLIZE_PY=$(RK_DIR)/optee_os/scripts/symbolize.py

TA_DIR=bin

symbolize:
	$(SYMBOLIZE_PY) -d $(TA_DIR)