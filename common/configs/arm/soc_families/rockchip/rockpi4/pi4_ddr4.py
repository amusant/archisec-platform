import m5
from m5.objects import *
from arm.main.abstract.mem_config import MemConfigurator

#MT53E512M32D1NP
#512M32 = 512 Meg x 32 (2devices with 2 channel each)
class LPDDR4_800(DRAMInterface):
    # size of device in bytes
    device_size = "2GiB"

    # bus with=32
    device_bus_width = 32

    # Programmable and on-the-fly burst lengths (BL = 16,32)
    burst_length = 32 #burstsize: 0b01: 32

    # Each device has a page (row buffer) size of 1 Kbyte (1K columns x8)
    device_rowbuffer_size = "1KiB"

    # 8x8 configuration, so 8 devices
    devices_per_rank = 1

    # one rank
    ranks_per_channel = 1



    #8 banks in all configurations
    banks_per_rank = 8

    # 800 MHz
    tCK = "1.25ns"

    # 8 beats across an x64 interface translates to 4 clocks @ 800 MHz
    tBURST = "5ns"

    # 
    tRCD = "18ns" # MAX(18ns, 4nCK)
    tCL = "0.625ns"#0.46tCK
    tRP = "21ns"#MAX(21ns, 3nCK)
    tRAS = "42ns"#MAX(42ns, 3nCK)
    tRRD = "10ns"#MAX(10ns, 4nCK)
    tXAW = "40ns" #tFAW=> four activation window
    activation_limit = 4
    tRFC = "280ns"

    tWR = "18ns"#MAX(18ns, 4nCK)

    tWTR = "10ns"#MAX(10ns, 8nCK)

    tRTP = "10ns"#MAX(7.5ns, 8nCK)

    #Assume symetry
    tRTW = tWTR

    # Default different rank bus delay to 2 CK, @800 MHz = 2.5 ns
    tCS = "2.5ns"

    tREFI = "3.904us"

    # active powerdown and precharge powerdown exit time
    tXP = "7.5ns" #MAX(7.5ns, 5nCK)

    # self refresh exit time
    tXS = "137.5ns"#MAX(tRFCab + 7.5ns, 2nCK) tRFCab=130
class RKPI4_DRAM_config(MemConfigurator):
    @staticmethod
    def mem_size(options):
        return "4GB"
    @staticmethod
    def extract_dram_layout(file_path) :
        array = []
        if file_path is not None and os.path.exists(file_path):
            with open(file_path, 'r') as f :
                for line in f :
                    array.extend(list(map(int, line.split(',;'))))
        return array
    @staticmethod
    def create_mem_intf(intf, r, i, intlv_bits, intlv_size,
                        xor_low_bit, options):
        """
        Helper function for creating a single memoy controller from the given
        options.  This function is invoked multiple times in config_mem function
        to create an array of controllers.
        """

        import math

        intlv_low_bit = int(math.log(intlv_size, 2))

        # Use basic hashing for the channel selection, and preferably use
        # the lower tag bits from the last level cache. As we do not know
        # the details of the caches here, make an educated guess. 4 MByte
        # 4-way associative with 64 byte cache lines is 6 offset bits and
        # 14 index bits.
        if xor_low_bit:
            xor_high_bit = xor_low_bit + intlv_bits - 1
        else:
            xor_high_bit = 0

        # Create an instance so we can figure out the address
        # mapping and row-buffer size
        interface = intf()


        # Only do this for DRAMs
        if issubclass(intf, m5.objects.DRAMInterface):
            # If the channel bits are appearing after the column
            # bits, we need to add the appropriate number of bits
            # for the row buffer size
            if interface.addr_mapping.value == "RoRaBaChCo":
                # This computation only really needs to happen
                # once, but as we rely on having an instance we
                # end up having to repeat it for each and every
                # one
                rowbuffer_size = (
                    interface.device_rowbuffer_size.value
                    * interface.devices_per_rank.value
                )

                intlv_low_bit = int(math.log(rowbuffer_size, 2))

        # We got all we need to configure the appropriate address
        # range
        print("mapping range:",hex(r.start),hex(r.size()))
        interface.range = m5.objects.AddrRange(
            r.start,
            size=r.size(),
            intlvHighBit=intlv_low_bit + intlv_bits - 1,
            xorHighBit=xor_high_bit,
            intlvBits=intlv_bits,
            intlvMatch=i,
        )
        return interface

    @staticmethod
    def config_mem(options, system,xbar,hmc_xbar=None):
        """
        Create the memory controllers based on the options and attach them.

        If requested, we make a multi-channel configuration of the
        selected memory controller class by creating multiple instances of
        the specific class. The individual controllers have their
        parameters set such that the address range is interleaved between
        them.
        """

        # Mandatory options
        opt_mem_channels = 2

        # Semi-optional options
        # Must have either mem_type or nvm_type or both
        opt_mem_type = LPDDR4_800


        # Optional options
        opt_elastic_trace_en = getattr(options, "elastic_trace_en", False)
        opt_mem_ranks = getattr(options, "mem_ranks", None)
        opt_dram_powerdown = getattr(options, "enable_dram_powerdown", None)
        opt_mem_channels_intlv = getattr(options, "mem_channels_intlv", 128)
        opt_xor_low_bit = getattr(options, "xor_low_bit", 0)

        subsystem = system

    

        nbr_mem_ctrls = opt_mem_channels

        import math
        from m5.util import fatal

        intlv_bits = int(math.log(nbr_mem_ctrls, 2))
        if 2**intlv_bits != nbr_mem_ctrls:
            fatal("Number of memory channels must be a power of 2")

        if opt_mem_type:
            intf = opt_mem_type

        mem_ctrls = []

        if opt_elastic_trace_en and not issubclass(intf, m5.objects.SimpleMemory):
            fatal(
                "When elastic trace is enabled, configure mem-type as "
                "simple-mem."
            )

        # The default behaviour is to interleave memory channels on 128
        # byte granularity, or cache line granularity if larger than 128
        # byte. This value is based on the locality seen across a large
        # range of workloads.
        intlv_size = max(opt_mem_channels_intlv, system.cache_line_size.value)

        # For every range (most systems will only have one), create an
        # array of memory interfaces and set their parameters to match
        # their address mapping in the case of a DRAM
        range_iter = 0
        for r in system.mem_ranges:
            # As the loops iterates across ranges, assign them alternatively
            # to DRAM and NVM if both configured, starting with DRAM
            range_iter += 1

            for i in range(nbr_mem_ctrls):
                    #if(opt_mem_type=="Ramulator"):
                    #    ctrl_intf= create_mem_intf(intf, r, i,
                    #    intlv_bits, intlv_size, opt_xor_low_bit,options)
                    #    mem_ctrls.append(ctrl_intf)
                    #elif opt_mem_type:
                    # Create the DRAM interface
                    dram_intf = RKPI4_DRAM_config.create_mem_intf(intf, r, i,
                    intlv_bits, intlv_size, opt_xor_low_bit,options)



                    # Set the number of ranks based on the command-line
                    # options if it was explicitly set
                    if (
                        issubclass(intf, m5.objects.DRAMInterface)
                        and opt_mem_ranks
                    ):
                        dram_intf.ranks_per_channel = opt_mem_ranks

                    # Enable low-power DRAM states if option is set
                    if issubclass(intf, m5.objects.DRAMInterface):
                        dram_intf.enable_dram_powerdown = opt_dram_powerdown

                    if opt_elastic_trace_en:
                        dram_intf.latency = "1ns"
                        print(
                            "For elastic trace, over-riding Simple Memory "
                            "latency to 1ns."
                        )

                    # Create the controller that will drive the interface
                    mem_ctrl = dram_intf.controller()

                    mem_ctrls.append(mem_ctrl)


        # Connect the controller to the xbar port
        for i in range(len(mem_ctrls)):
                # Connect the controllers to the membus
                mem_ctrls[i].port = xbar.mem_side_ports

        subsystem.mem_ctrls = mem_ctrls