
-include mk/common.mk

all:$(TARGET_ATTACK_MOD) $(TARGET_ATTACK)

attack_mod: $(TARGET_ATTACK_MOD)
	
attack_bin:$(TARGET_ATTACK)


export TARGET_BIN_FOLDER:=bin
$(TARGET_ATTACK_MOD):
	make -f mk/attack_mod.mk

$(TARGET_ATTACK):
	make -f mk/attack.mk

clean:
	rm -rf obj
	rm -rf bin