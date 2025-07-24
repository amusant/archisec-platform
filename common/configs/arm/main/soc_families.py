

from arm.soc_families.rockchip.soc_config.rockpi4 import rockpi4_soc_conf,SoC_Config

from arm.soc_families.optee_vexpress.soc_config.vexpress import vexpress_soc_conf

import sys
soc_families={
    "rockpi4":rockpi4_soc_conf,
    "vexpress":vexpress_soc_conf
}


def soc_conf_resolver(args)->SoC_Config:
    family=soc_families[args.soc_family]
    soc_config=args.soc_config
    if soc_config not in family:
        print("ERROR", soc_config,"not in family:",args.soc_family)
        print("available config for",args.soc_family,":",list(family.keys()))
        sys.exit(1)
    return family[soc_config]