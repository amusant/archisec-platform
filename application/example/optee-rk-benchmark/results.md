
# running benchmarks on real hardware

results:

    [    0.908406] EXT4-fs (mmcblk0p5): re-mounted 45586d19-76cd-4b79-8a0c-53215eb1da04. Quota mode: none.
    Starting syslogd: OK
    Starting klogd: OK
    Running sysctl: OK
    Saving random seed: [    6.944408] random: crng init done
    OK
    Set permissions on /dev/tee*: OK
    Create/set permissions on /data/tee: OK
    Starting tee-supplicant: Using device /dev/teepriv0.
    D/TC:? 0 tee_ta_init_session_with_context:624 Re-open TA 7011a688-ddde-4053-a5a9-7b3c4ddf13b8
    ODK
    /TC:? 0 tee_ta_close_session:529 csess 0x300dff30 id 1
    D/TC:? 0 tee_ta_close_session:548 Destroy session
    Starting network: OK
    devmem 0xFF170000 32: 0x00000000
    Launching m5 test function
    is_m5: false
    We are not in gem5
    mounting /dev/mmcblk0p6 on /mnt
    [    7.197526] EXT4-fs (mmcblk0p6): mounted filesystem 97faf321-16d1-4e18-80d5-31127570caf9 without journal. Quota mode: none.

    Welcome to Buildroot, type root or test to login
    buildroot login: root
    # sh [   10.735068] platform ff320000.syscon:io-domains: deferred probe pending
    [   10.735669] platform ff770000.syscon:io-domains: deferred probe pending
    [   10.736297] platform cpufreq-dt: deferred probe pending
    [   10.736763] platform sdio-pwrseq: deferred probe pending
    # sh /mnt/auto.rcS
    auto.rcS script
    BARNES               RADIX                input.barnes
    FFT                  WATER-SPATIAL        input.water-spatial
    FMM                  auto.rcS             lost+found
    LU                   input.16384          stream
    OCEAN                input.2048
    RADIOSITY            input.256
    not running on gem5
    cpu=4
    taskset:16
    FMM
    Creating a two cluster, non uniform distribution for 256 particles
    Starting FMM with 1 processor
    Finished FMM
                                       PROCESS STATISTICS
                 Track        Tree        List        Part        Pass       Inter        Bar        Intra       Other
     Proc        Time         Time        Time        Time        Time       Time         Time       Time        Time
        0        10156         107         225          52        1799        7835           2          57          76
      Avg        10156         107         225          52        1799        7835           2          57          76

                                       TIMING INFORMATION
    Start time                        :         13260417
    Initialization finish time        :         13288863
    Overall finish time               :         13299020
    Total time with initialization    :            38603
    Total time without initialization :            10156

    Total time for steps 3 to 5 :        10156

    16 FFT

    FFT with Blocking Transpose
       1024 Complex Doubles
       1 Processors
       65536 Cache lines
       16 Byte line size
       4096 Bytes per page


                     PROCESS STATISTICS
                Computation      Transpose     Transpose
     Proc          Time            Time        Fraction
        0               443             86       0.19413

                     TIMING INFORMATION
    Start time                        :         13408538
    Initialization finish time        :         13424387
    Overall finish time               :         13424830
    Total time with initialization    :            16292
    Total time without initialization :              443
    Overall transpose time            :               86
    Overall transpose fraction        :          0.19413

    BARNES

                    Hack code: Plummer model

         nbody     dtime       eps       tol     dtout     tstop    fcells     NPROC
         16384   0.02500    0.0500      1.00     0.250     0.075      2.00         1

    COMPUTESTART  =     13468121
    COMPUTEEND    =     16769911
    COMPUTETIME   =      3301790
    TRACKTIME     =      1648421
    PARTITIONTIME =         5599     0.00
    TREEBUILDTIME =        40384     0.02
    FORCECALCTIME =      1594983     0.97
    RESTTIME      =         7455     0.00
    LU

    Blocked Dense LU Factorization
         512 by 512 Matrix
         1 Processors
         16 by 16 Element Blocks


                                PROCESS STATISTICS
                  Total      Diagonal     Perimeter      Interior       Barrier
     Proc         Time         Time         Time           Time          Time
        0        167735           275         10005        157414            29

                                TIMING INFORMATION
    Start time                        :         16784649
    Initialization finish time        :         16826074
    Overall finish time               :         16993810
    Total time with initialization    :           209161
    Total time without initialization :           167736

    OCEAN

    Ocean simulation with W-cycle multigrid solver
        Processors                         : 1
        Grid size                          : 258 x 258
        Grid resolution (meters)           : 20000.00
        Time between relaxations (seconds) : 28800
        Error tolerance                    : 1e-07


                           PROCESS STATISTICS
                      Total          Multigrid         Multigrid
     Proc             Time             Time            Fraction
        0            251028             103784             0.413

                           TIMING INFORMATION
    Start time                        :         17013244
    Initialization finish time        :         17217642
    Overall finish time               :         17468671
    Total time with initialization    :           455427
    Total time without initialization :           251029
        (excludes first timestep)

    RADIX

    Integer Radix Sort
         262144 Keys
         1 Processors
         Radix = 1024
         Max key = 524288


                     PROCESS STATISTICS
                   Total            Rank            Sort
     Proc          Time             Time            Time
        0          29013            7374           21632

                     TIMING INFORMATION
    Start time                        :         17486922
    Initialization finish time        :         17610438
    Overall finish time               :         17639451
    Total time with initialization    :           152529
    Total time without initialization :            29013

    RADIOSITY
    TIMING STATISTICS MEASURED BY MAIN PROCESS:
            Overall start time                  17701731
            Overall end time                    24759334
            Total time with initialization               7057603
            Total time without initialization                    7057599
    Rasiosity Statistics

        Histogram of interactions/elem
             Interactions  Occurrence
             -------------------------------
             (Over 100)      251 (88031.617188)
                100          4 (9204.613281)
                98          2 (25704.033203)
                97          1 (31762.785156)
                94          1 (36381.175781)
                93          2 (68955.140625)
                92          2 (35352.859375)
                89          8 (29672.091797)
                88          1 (7623.520020)
                87          3 (5047.374512)
                86          2 (19079.125000)
                85          1 (9905.465820)
                83          2 (39811.714844)
                82          1 (3241.141113)
                81          1 (3889.380859)
                80          1 (7623.680664)
                79          2 (43429.179688)
                78          1 (37736.035156)
                77          2 (35377.710938)
                76          4 (13403.515625)
                75          1 (12109.299805)
                73          1 (5919.844727)
                71          2 (8795.727539)
                66          3 (114295.914062)
                64          1 (3025.241699)
                62          1 (2989.861328)
                61          2 (3414.355469)
                60          4 (90725.953125)
                59          1 (5359.627930)
                58          3 (1088.966919)
                57          5 (137147.031250)
                56          1 (3587.570068)
                55          5 (208570.609375)
                54          2 (214423.765625)
                53          1 (340200.843750)
                52          5 (230749.531250)
                51          1 (133874.281250)
                50          1 (2252.088623)
                49          2 (215123.765625)
                48          3 (173431.406250)
                46          1 (90046.687500)
                45          3 (263011.406250)
                44          6 (131505.703125)
                43          2 (215123.765625)
                42          3 (60605.839844)
                41          4 (229098.500000)
                40          4 (68001.367188)
                39          7 (90959.898438)
                38          2 (170248.343750)
                37          5 (61147.570312)
                36          7 (87202.250000)
                35          4 (65371.917969)
                34          8 (78616.265625)
                33          9 (115612.984375)
                32          7 (74654.929688)
                31          13 (122834.695312)
                30          11 (91329.617188)
                29          11 (104006.757812)
                28          26 (35068.324219)
                27          18 (75446.937500)
                26          18 (80392.742188)
                25          34 (29819.449219)
                24          29 (62464.332031)
                23          11 (22348.607422)
                22          49 (18360.882812)
                21          66 (16662.718750)
                20          105 (7498.951172)
                19          56 (28214.103516)
                18          241 (5432.297852)
                17          139 (10233.596680)
                16          1209 (2778.080811)
                15          160 (8456.880859)
                14          197 (8358.621094)
                13          355 (6013.185059)
                12          776 (4169.137207)
                11          309 (7473.729004)
                10          798 (4023.100342)
                9          815 (3496.145752)
                8          2371 (2118.293701)
                7          287 (6415.223145)
                6          528 (5144.485352)
                5          869 (3187.454346)
                4          1381 (3299.852295)
                3          538 (5472.096191)
                2          2559 (3403.856689)
                1          1068 (3812.146240)
                0          1652 (5129.768555)
        Configurations
            Patch assignment: Static equal number
            Always inserting at top of list for visibility testing (not sorted)
            Recursive pruning enabled for BSP tree traversal
            Patch cache:      Enabled
            Always check all other queues when task stealing (not neighbor scheme)
        Parameters
            Number of processors:    1
            Number of task queues:   1
            Number of tasks / queue: 200
            Area epsilon:            2000.000000
            #inter parallel refine:  5
            #visibility comp / task: 4
            BF epsilon:              0.015000
            Energy convergence:      0.005000
        Iterations to converge:   6 times
        Resource Usage
            Number of patches:            364
            Total number of elements:     17108
            Total number of interactions: 168904
                      completely visible: 81578
                    completely invisible: 33410
                       partially visible: 53916
            Interaction coherence (root interaction not counted)
                   Common for 4 siblings: 74152
                   Common for 3 siblings: 25896
                   Common for 2 siblings: 10846
                   Common for no sibling: 8058
            Avg. elements per patch:      47.0
            Avg. interactions per patch:  464.0
            Avg. interactions per element:9.9
            Number of elements in equivalent uniform mesh: 17083
            Elem(hierarchical)/Elem(uniform): 100.15%
    WATER-SPATIAL
    Using 1 procs on 3 steps of 512 mols
    Other parameters:
            TSTEP = 1.50e-16
            NORDER = 6
            NSAVE = -1
            NRST = 3000
            NPRINT = 3
            NFMC = 0
            CUTOFF = 6.212752

    64 boxes with 1 processors


    TEMPERATURE                =   298.00 K
    DENSITY                    =  0.99800 G/C.C.
    NUMBER OF MOLECULES        =      512
    NUMBER OF PROCESSORS       =        1
    TIME STEP                  = 1.50e-01 SEC
    ORDER USED TO SOLVE F=MA   =        6
    NO. OF TIME STEPS          =        3
    FREQUENCY OF DATA SAVING   =       -1
    FREQUENCY TO WRITE RST FILE=     3000
    xprocs = 1      yprocs = 1      zprocs = 1
    x_inc = 4        y_inc = 4       z_inc = 4
    x_left = 0       y_left = 0      z_left = 0
    SPHERICAL CUTOFF RADIUS    =   6.2128 ANGSTROM
    Error in opening file random.in
    stream
    -------------------------------------------------------------
    STREAM version $Revision: 5.10 $
    -------------------------------------------------------------
    This system uses 8 bytes per array element.
    -------------------------------------------------------------
    Array size = 10000000 (elements), Offset = 0 (elements)
    Memory per array = 76.3 MiB (= 0.1 GiB).
    Total memory required = 228.9 MiB (= 0.2 GiB).
    Each kernel will be executed 10 times.
     The *best* time for each kernel (excluding the first iteration)
     will be used to compute the reported bandwidth.
    -------------------------------------------------------------
    Your clock granularity/precision appears to be 1 microseconds.
    Each test below will take on the order of 36589 microseconds.
       (= 36589 clock ticks)
    Increase the size of the arrays if this shows that
    you are not getting at least 20 clock ticks per test.
    -------------------------------------------------------------
    WARNING -- The above is only a rough guideline.
    For best results, please be sure you know the
    precision of your system timer.
    -------------------------------------------------------------
    Function    Best Rate MB/s  Avg time     Min time     Max time
    Copy:            4239.9     0.037780     0.037737     0.037846
    Scale:           4284.5     0.037358     0.037344     0.037404
    Add:             3461.1     0.069378     0.069342     0.069437
    Triad:           3457.2     0.069449     0.069421     0.069481
    -------------------------------------------------------------
    Solution Validates: avg error less than 1.000000e-13 on all three arrays
    -------------------------------------------------------------
    cpu=0
    taskset:1
    FMM
    Creating a two cluster, non uniform distribution for 256 particles
    Starting FMM with 1 processor
    Finished FMM
                                       PROCESS STATISTICS
                 Track        Tree        List        Part        Pass       Inter        Bar        Intra       Other
     Proc        Time         Time        Time        Time        Time       Time         Time       Time        Time
        0        21432         159         314         101        2965       17673           3         138          71
      Avg        21432         159         314         101        2965       17673           3         138          71

                                       TIMING INFORMATION
    Start time                        :         27366229
    Initialization finish time        :         27382449
    Overall finish time               :         27403881
    Total time with initialization    :            37652
    Total time without initialization :            21432

    Total time for steps 3 to 5 :        21432

    1 FFT

    FFT with Blocking Transpose
       1024 Complex Doubles
       1 Processors
       65536 Cache lines
       16 Byte line size
       4096 Bytes per page


                     PROCESS STATISTICS
                Computation      Transpose     Transpose
     Proc          Time            Time        Fraction
        0               429             77       0.17949

                     TIMING INFORMATION
    Start time                        :         27463895
    Initialization finish time        :         27465166
    Overall finish time               :         27465595
    Total time with initialization    :             1700
    Total time without initialization :              429
    Overall transpose time            :               77
    Overall transpose fraction        :          0.17949

    BARNES

                    Hack code: Plummer model

         nbody     dtime       eps       tol     dtout     tstop    fcells     NPROC
         16384   0.02500    0.0500      1.00     0.250     0.075      2.00         1

    COMPUTESTART  =     27499833
    COMPUTEEND    =     33547619
    COMPUTETIME   =      6047786
    TRACKTIME     =      3008817
    PARTITIONTIME =        12348     0.00
    TREEBUILDTIME =        67477     0.02
    FORCECALCTIME =      2913460     0.97
    RESTTIME      =        15532     0.01
    LU

    Blocked Dense LU Factorization
         512 by 512 Matrix
         1 Processors
         16 by 16 Element Blocks


                                PROCESS STATISTICS
                  Total      Diagonal     Perimeter      Interior       Barrier
     Proc         Time         Time         Time           Time          Time
        0        574072           785         32335        540857            74

                                TIMING INFORMATION
    Start time                        :         33557410
    Initialization finish time        :         33624459
    Overall finish time               :         34198533
    Total time with initialization    :           641123
    Total time without initialization :           574074

    OCEAN

    Ocean simulation with W-cycle multigrid solver
        Processors                         : 1
        Grid size                          : 258 x 258
        Grid resolution (meters)           : 20000.00
        Time between relaxations (seconds) : 28800
        Error tolerance                    : 1e-07


                           PROCESS STATISTICS
                      Total          Multigrid         Multigrid
     Proc             Time             Time            Fraction
        0            821465             361908             0.441

                           TIMING INFORMATION
    Start time                        :         34207183
    Initialization finish time        :         34817061
    Overall finish time               :         35638528
    Total time with initialization    :          1431345
    Total time without initialization :           821467
        (excludes first timestep)

    RADIX

    Integer Radix Sort
         262144 Keys
         1 Processors
         Radix = 1024
         Max key = 524288


                     PROCESS STATISTICS
                   Total            Rank            Sort
     Proc          Time             Time            Time
        0          33416            8472           24929

                     TIMING INFORMATION
    Start time                        :         35653934
    Initialization finish time        :         35794872
    Overall finish time               :         35828288
    Total time with initialization    :           174354
    Total time without initialization :            33416

    RADIOSITY
    TIMING STATISTICS MEASURED BY MAIN PROCESS:
            Overall start time                  35880305
            Overall end time                    51287638
            Total time with initialization              15407333
            Total time without initialization                   15407326
    Rasiosity Statistics

        Histogram of interactions/elem
             Interactions  Occurrence
             -------------------------------
             (Over 100)      251 (88031.617188)
                100          4 (9204.613281)
                98          2 (25704.033203)
                97          1 (31762.785156)
                94          1 (36381.175781)
                93          2 (68955.140625)
                92          2 (35352.859375)
                89          8 (29672.091797)
                88          1 (7623.520020)
                87          3 (5047.374512)
                86          2 (19079.125000)
                85          1 (9905.465820)
                83          2 (39811.714844)
                82          1 (3241.141113)
                81          1 (3889.380859)
                80          1 (7623.680664)
                79          2 (43429.179688)
                78          1 (37736.035156)
                77          2 (35377.710938)
                76          4 (13403.515625)
                75          1 (12109.299805)
                73          1 (5919.844727)
                71          2 (8795.727539)
                66          3 (114295.914062)
                64          1 (3025.241699)
                62          1 (2989.861328)
                61          2 (3414.355469)
                60          4 (90725.953125)
                59          1 (5359.627930)
                58          3 (1088.966919)
                57          5 (137147.031250)
                56          1 (3587.570068)
                55          5 (208570.609375)
                54          2 (214423.765625)
                53          1 (340200.843750)
                52          5 (230749.531250)
                51          1 (133874.281250)
                50          1 (2252.088623)
                49          2 (215123.765625)
                48          3 (173431.406250)
                46          1 (90046.687500)
                45          3 (263011.406250)
                44          6 (131505.703125)
                43          2 (215123.765625)
                42          3 (60605.839844)
                41          4 (229098.500000)
                40          4 (68001.367188)
                39          7 (90959.898438)
                38          2 (170248.343750)
                37          5 (61147.570312)
                36          7 (87202.250000)
                35          4 (65371.917969)
                34          8 (78616.265625)
                33          9 (115612.984375)
                32          7 (74654.929688)
                31          13 (122834.695312)
                30          11 (91329.617188)
                29          11 (104006.757812)
                28          26 (35068.324219)
                27          18 (75446.937500)
                26          18 (80392.742188)
                25          34 (29819.449219)
                24          29 (62464.332031)
                23          11 (22348.607422)
                22          49 (18360.882812)
                21          66 (16662.718750)
                20          105 (7498.951172)
                19          56 (28214.103516)
                18          241 (5432.297852)
                17          139 (10233.596680)
                16          1209 (2778.080811)
                15          160 (8456.880859)
                14          197 (8358.621094)
                13          355 (6013.185059)
                12          776 (4169.137207)
                11          309 (7473.729004)
                10          798 (4023.100342)
                9          815 (3496.145752)
                8          2371 (2118.293701)
                7          287 (6415.223145)
                6          528 (5144.485352)
                5          869 (3187.454346)
                4          1381 (3299.852295)
                3          538 (5472.096191)
                2          2559 (3403.856689)
                1          1068 (3812.146240)
                0          1652 (5129.768555)
        Configurations
            Patch assignment: Static equal number
            Always inserting at top of list for visibility testing (not sorted)
            Recursive pruning enabled for BSP tree traversal
            Patch cache:      Enabled
            Always check all other queues when task stealing (not neighbor scheme)
        Parameters
            Number of processors:    1
            Number of task queues:   1
            Number of tasks / queue: 200
            Area epsilon:            2000.000000
            #inter parallel refine:  5
            #visibility comp / task: 4
            BF epsilon:              0.015000
            Energy convergence:      0.005000
        Iterations to converge:   6 times
        Resource Usage
            Number of patches:            364
            Total number of elements:     17108
            Total number of interactions: 168904
                      completely visible: 81578
                    completely invisible: 33410
                       partially visible: 53916
            Interaction coherence (root interaction not counted)
                   Common for 4 siblings: 74152
                   Common for 3 siblings: 25896
                   Common for 2 siblings: 10846
                   Common for no sibling: 8058
            Avg. elements per patch:      47.0
            Avg. interactions per patch:  464.0
            Avg. interactions per element:9.9
            Number of elements in equivalent uniform mesh: 17083
            Elem(hierarchical)/Elem(uniform): 100.15%
    WATER-SPATIAL
    Using 1 procs on 3 steps of 512 mols
    Other parameters:
            TSTEP = 1.50e-16
            NORDER = 6
            NSAVE = -1
            NRST = 3000
            NPRINT = 3
            NFMC = 0
            CUTOFF = 6.212752

    64 boxes with 1 processors


    TEMPERATURE                =   298.00 K
    DENSITY                    =  0.99800 G/C.C.
    NUMBER OF MOLECULES        =      512
    NUMBER OF PROCESSORS       =        1
    TIME STEP                  = 1.50e-01 SEC
    ORDER USED TO SOLVE F=MA   =        6
    NO. OF TIME STEPS          =        3
    FREQUENCY OF DATA SAVING   =       -1
    FREQUENCY TO WRITE RST FILE=     3000
    xprocs = 1      yprocs = 1      zprocs = 1
    x_inc = 4        y_inc = 4       z_inc = 4
    x_left = 0       y_left = 0      z_left = 0
    SPHERICAL CUTOFF RADIUS    =   6.2128 ANGSTROM
    Error in opening file random.in
    stream
    -------------------------------------------------------------
    STREAM version $Revision: 5.10 $
    -------------------------------------------------------------
    This system uses 8 bytes per array element.
    -------------------------------------------------------------
    Array size = 10000000 (elements), Offset = 0 (elements)
    Memory per array = 76.3 MiB (= 0.1 GiB).
    Total memory required = 228.9 MiB (= 0.2 GiB).
    Each kernel will be executed 10 times.
     The *best* time for each kernel (excluding the first iteration)
     will be used to compute the reported bandwidth.
    -------------------------------------------------------------
    Your clock granularity/precision appears to be 1 microseconds.
    Each test below will take on the order of 139400 microseconds.
       (= 139400 clock ticks)
    Increase the size of the arrays if this shows that
    you are not getting at least 20 clock ticks per test.
    -------------------------------------------------------------
    WARNING -- The above is only a rough guideline.
    For best results, please be sure you know the
    precision of your system timer.
    -------------------------------------------------------------
    Function    Best Rate MB/s  Avg time     Min time     Max time
    Copy:            2882.9     0.056341     0.055499     0.057797
    Scale:           1160.2     0.140080     0.137911     0.142467
    Add:             1259.9     0.190617     0.190485     0.190799
    Triad:           1027.5     0.233661     0.233586     0.233721
    -------------------------------------------------------------
    Solution Validates: avg error less than 1.000000e-13 on all three arrays
    -------------------------------------------------------------
    # sh /mnt/auto.rcS
    auto.rcS script
    BARNES               RADIX                input.barnes
    FFT                  WATER-SPATIAL        input.water-spatial
    FMM                  auto.rcS             lost+found
    LU                   input.16384          stream
    OCEAN                input.2048           times
    RADIOSITY            input.256
    not running on gem5
    cpu=4
    taskset:16
    FMM
    Creating a two cluster, non uniform distribution for 256 particles
    Starting FMM with 1 processor
    Finished FMM
                                       PROCESS STATISTICS
                 Track        Tree        List        Part        Pass       Inter        Bar        Intra       Other
     Proc        Time         Time        Time        Time        Time       Time         Time       Time        Time
        0        10876         129         291          71        1996        8245           3          60          77
      Avg        10876         129         291          71        1996        8245           3          60          77

                                       TIMING INFORMATION
    Start time                        :        570827072
    Initialization finish time        :        570843252
    Overall finish time               :        570854128
    Total time with initialization    :            27056
    Total time without initialization :            10876

    Total time for steps 3 to 5 :        10876

    16 FFT

    FFT with Blocking Transpose
       1024 Complex Doubles
       1 Processors
       65536 Cache lines
       16 Byte line size
       4096 Bytes per page


                     PROCESS STATISTICS
                Computation      Transpose     Transpose
     Proc          Time            Time        Fraction
        0               459            103       0.22440

                     TIMING INFORMATION
    Start time                        :        571098146
    Initialization finish time        :        571099227
    Overall finish time               :        571099686
    Total time with initialization    :             1540
    Total time without initialization :              459
    Overall transpose time            :              103
    Overall transpose fraction        :          0.22440

    BARNES

                    Hack code: Plummer model

         nbody     dtime       eps       tol     dtout     tstop    fcells     NPROC
         16384   0.02500    0.0500      1.00     0.250     0.075      2.00         1

    COMPUTESTART  =    571130990
    COMPUTEEND    =    574440441
    COMPUTETIME   =      3309451
    TRACKTIME     =      1648699
    PARTITIONTIME =         5751     0.00
    TREEBUILDTIME =        40654     0.02
    FORCECALCTIME =      1594752     0.97
    RESTTIME      =         7542     0.00
    LU

    Blocked Dense LU Factorization
         512 by 512 Matrix
         1 Processors
         16 by 16 Element Blocks


                                PROCESS STATISTICS
                  Total      Diagonal     Perimeter      Interior       Barrier
     Proc         Time         Time         Time           Time          Time
        0        167041           273         10132        156587            41

                                TIMING INFORMATION
    Start time                        :        574448759
    Initialization finish time        :        574487617
    Overall finish time               :        574654659
    Total time with initialization    :           205900
    Total time without initialization :           167042

    OCEAN

    Ocean simulation with W-cycle multigrid solver
        Processors                         : 1
        Grid size                          : 258 x 258
        Grid resolution (meters)           : 20000.00
        Time between relaxations (seconds) : 28800
        Error tolerance                    : 1e-07


                           PROCESS STATISTICS
                      Total          Multigrid         Multigrid
     Proc             Time             Time            Fraction
        0            247849             103255             0.417

                           TIMING INFORMATION
    Start time                        :        574662234
    Initialization finish time        :        574877516
    Overall finish time               :        575125367
    Total time with initialization    :           463133
    Total time without initialization :           247851
        (excludes first timestep)

    RADIX

    Integer Radix Sort
         262144 Keys
         1 Processors
         Radix = 1024
         Max key = 524288


                     PROCESS STATISTICS
                   Total            Rank            Sort
     Proc          Time             Time            Time
        0          28952            7274           21672

                     TIMING INFORMATION
    Start time                        :        575136281
    Initialization finish time        :        575258938
    Overall finish time               :        575287890
    Total time with initialization    :           151609
    Total time without initialization :            28952

    RADIOSITY
    TIMING STATISTICS MEASURED BY MAIN PROCESS:
            Overall start time                 575333853
            Overall end time                   582380478
            Total time with initialization               7046625
            Total time without initialization                    7046621
    Rasiosity Statistics

        Histogram of interactions/elem
             Interactions  Occurrence
             -------------------------------
             (Over 100)      251 (88031.617188)
                100          4 (9204.613281)
                98          2 (25704.033203)
                97          1 (31762.785156)
                94          1 (36381.175781)
                93          2 (68955.140625)
                92          2 (35352.859375)
                89          8 (29672.091797)
                88          1 (7623.520020)
                87          3 (5047.374512)
                86          2 (19079.125000)
                85          1 (9905.465820)
                83          2 (39811.714844)
                82          1 (3241.141113)
                81          1 (3889.380859)
                80          1 (7623.680664)
                79          2 (43429.179688)
                78          1 (37736.035156)
                77          2 (35377.710938)
                76          4 (13403.515625)
                75          1 (12109.299805)
                73          1 (5919.844727)
                71          2 (8795.727539)
                66          3 (114295.914062)
                64          1 (3025.241699)
                62          1 (2989.861328)
                61          2 (3414.355469)
                60          4 (90725.953125)
                59          1 (5359.627930)
                58          3 (1088.966919)
                57          5 (137147.031250)
                56          1 (3587.570068)
                55          5 (208570.609375)
                54          2 (214423.765625)
                53          1 (340200.843750)
                52          5 (230749.531250)
                51          1 (133874.281250)
                50          1 (2252.088623)
                49          2 (215123.765625)
                48          3 (173431.406250)
                46          1 (90046.687500)
                45          3 (263011.406250)
                44          6 (131505.703125)
                43          2 (215123.765625)
                42          3 (60605.839844)
                41          4 (229098.500000)
                40          4 (68001.367188)
                39          7 (90959.898438)
                38          2 (170248.343750)
                37          5 (61147.570312)
                36          7 (87202.250000)
                35          4 (65371.917969)
                34          8 (78616.265625)
                33          9 (115612.984375)
                32          7 (74654.929688)
                31          13 (122834.695312)
                30          11 (91329.617188)
                29          11 (104006.757812)
                28          26 (35068.324219)
                27          18 (75446.937500)
                26          18 (80392.742188)
                25          34 (29819.449219)
                24          29 (62464.332031)
                23          11 (22348.607422)
                22          49 (18360.882812)
                21          66 (16662.718750)
                20          105 (7498.951172)
                19          56 (28214.103516)
                18          241 (5432.297852)
                17          139 (10233.596680)
                16          1209 (2778.080811)
                15          160 (8456.880859)
                14          197 (8358.621094)
                13          355 (6013.185059)
                12          776 (4169.137207)
                11          309 (7473.729004)
                10          798 (4023.100342)
                9          815 (3496.145752)
                8          2371 (2118.293701)
                7          287 (6415.223145)
                6          528 (5144.485352)
                5          869 (3187.454346)
                4          1381 (3299.852295)
                3          538 (5472.096191)
                2          2559 (3403.856689)
                1          1068 (3812.146240)
                0          1652 (5129.768555)
        Configurations
            Patch assignment: Static equal number
            Always inserting at top of list for visibility testing (not sorted)
            Recursive pruning enabled for BSP tree traversal
            Patch cache:      Enabled
            Always check all other queues when task stealing (not neighbor scheme)
        Parameters
            Number of processors:    1
            Number of task queues:   1
            Number of tasks / queue: 200
            Area epsilon:            2000.000000
            #inter parallel refine:  5
            #visibility comp / task: 4
            BF epsilon:              0.015000
            Energy convergence:      0.005000
        Iterations to converge:   6 times
        Resource Usage
            Number of patches:            364
            Total number of elements:     17108
            Total number of interactions: 168904
                      completely visible: 81578
                    completely invisible: 33410
                       partially visible: 53916
            Interaction coherence (root interaction not counted)
                   Common for 4 siblings: 74152
                   Common for 3 siblings: 25896
                   Common for 2 siblings: 10846
                   Common for no sibling: 8058
            Avg. elements per patch:      47.0
            Avg. interactions per patch:  464.0
            Avg. interactions per element:9.9
            Number of elements in equivalent uniform mesh: 17083
            Elem(hierarchical)/Elem(uniform): 100.15%
    WATER-SPATIAL
    Using 1 procs on 3 steps of 512 mols
    Other parameters:
            TSTEP = 1.50e-16
            NORDER = 6
            NSAVE = -1
            NRST = 3000
            NPRINT = 3
            NFMC = 0
            CUTOFF = 6.212752

    64 boxes with 1 processors


    TEMPERATURE                =   298.00 K
    DENSITY                    =  0.99800 G/C.C.
    NUMBER OF MOLECULES        =      512
    NUMBER OF PROCESSORS       =        1
    TIME STEP                  = 1.50e-01 SEC
    ORDER USED TO SOLVE F=MA   =        6
    NO. OF TIME STEPS          =        3
    FREQUENCY OF DATA SAVING   =       -1
    FREQUENCY TO WRITE RST FILE=     3000
    xprocs = 1      yprocs = 1      zprocs = 1
    x_inc = 4        y_inc = 4       z_inc = 4
    x_left = 0       y_left = 0      z_left = 0
    SPHERICAL CUTOFF RADIUS    =   6.2128 ANGSTROM
    Error in opening file random.in
    stream
    -------------------------------------------------------------
    STREAM version $Revision: 5.10 $
    -------------------------------------------------------------
    This system uses 8 bytes per array element.
    -------------------------------------------------------------
    Array size = 10000000 (elements), Offset = 0 (elements)
    Memory per array = 76.3 MiB (= 0.1 GiB).
    Total memory required = 228.9 MiB (= 0.2 GiB).
    Each kernel will be executed 10 times.
     The *best* time for each kernel (excluding the first iteration)
     will be used to compute the reported bandwidth.
    -------------------------------------------------------------
    Your clock granularity/precision appears to be 1 microseconds.
    Each test below will take on the order of 36342 microseconds.
       (= 36342 clock ticks)
    Increase the size of the arrays if this shows that
    you are not getting at least 20 clock ticks per test.
    -------------------------------------------------------------
    WARNING -- The above is only a rough guideline.
    For best results, please be sure you know the
    precision of your system timer.
    -------------------------------------------------------------
    Function    Best Rate MB/s  Avg time     Min time     Max time
    Copy:            4241.0     0.037742     0.037727     0.037763
    Scale:           4289.5     0.037325     0.037300     0.037343
    Add:             3464.4     0.069302     0.069276     0.069354
    Triad:           3461.1     0.069375     0.069343     0.069414
    -------------------------------------------------------------
    Solution Validates: avg error less than 1.000000e-13 on all three arrays
    -------------------------------------------------------------
    cpu=0
    taskset:1
    FMM
    Creating a two cluster, non uniform distribution for 256 particles
    Starting FMM with 1 processor
    Finished FMM
                                       PROCESS STATISTICS
                 Track        Tree        List        Part        Pass       Inter        Bar        Intra       Other
     Proc        Time         Time        Time        Time        Time       Time         Time       Time        Time
        0        21409         158         314          98        2984       17636           2         138          70
      Avg        21409         158         314          98        2984       17636           2         138          70

                                       TIMING INFORMATION
    Start time                        :        584965189
    Initialization finish time        :        584981398
    Overall finish time               :        585002807
    Total time with initialization    :            37618
    Total time without initialization :            21409

    Total time for steps 3 to 5 :        21409

    1 FFT

    FFT with Blocking Transpose
       1024 Complex Doubles
       1 Processors
       65536 Cache lines
       16 Byte line size
       4096 Bytes per page


                     PROCESS STATISTICS
                Computation      Transpose     Transpose
     Proc          Time            Time        Fraction
        0               433             77       0.17783

                     TIMING INFORMATION
    Start time                        :        585060741
    Initialization finish time        :        585061911
    Overall finish time               :        585062344
    Total time with initialization    :             1603
    Total time without initialization :              433
    Overall transpose time            :               77
    Overall transpose fraction        :          0.17783

    BARNES

                    Hack code: Plummer model

         nbody     dtime       eps       tol     dtout     tstop    fcells     NPROC
         16384   0.02500    0.0500      1.00     0.250     0.075      2.00         1

    COMPUTESTART  =    585096179
    COMPUTEEND    =    591150339
    COMPUTETIME   =      6054160
    TRACKTIME     =      3009970
    PARTITIONTIME =        12364     0.00
    TREEBUILDTIME =        67405     0.02
    FORCECALCTIME =      2914670     0.97
    RESTTIME      =        15531     0.01
    LU

    Blocked Dense LU Factorization
         512 by 512 Matrix
         1 Processors
         16 by 16 Element Blocks


                                PROCESS STATISTICS
                  Total      Diagonal     Perimeter      Interior       Barrier
     Proc         Time         Time         Time           Time          Time
        0        573074           791         32373        539816            74

                                TIMING INFORMATION
    Start time                        :        591160582
    Initialization finish time        :        591227771
    Overall finish time               :        591800846
    Total time with initialization    :           640264
    Total time without initialization :           573075

    OCEAN

    Ocean simulation with W-cycle multigrid solver
        Processors                         : 1
        Grid size                          : 258 x 258
        Grid resolution (meters)           : 20000.00
        Time between relaxations (seconds) : 28800
        Error tolerance                    : 1e-07


                           PROCESS STATISTICS
                      Total          Multigrid         Multigrid
     Proc             Time             Time            Fraction
        0            775626             361562             0.466

                           TIMING INFORMATION
    Start time                        :        591809648
    Initialization finish time        :        592407622
    Overall finish time               :        593183251
    Total time with initialization    :          1373603
    Total time without initialization :           775629
        (excludes first timestep)

    RADIX

    Integer Radix Sort
         262144 Keys
         1 Processors
         Radix = 1024
         Max key = 524288


                     PROCESS STATISTICS
                   Total            Rank            Sort
     Proc          Time             Time            Time
        0          32465            8427           24023

                     TIMING INFORMATION
    Start time                        :        593197655
    Initialization finish time        :        593338619
    Overall finish time               :        593371084
    Total time with initialization    :           173429
    Total time without initialization :            32465

    RADIOSITY
    TIMING STATISTICS MEASURED BY MAIN PROCESS:
            Overall start time                 593423115
            Overall end time                   608825643
            Total time with initialization              15402528
            Total time without initialization                   15402522
    Rasiosity Statistics

        Histogram of interactions/elem
             Interactions  Occurrence
             -------------------------------
             (Over 100)      251 (88031.617188)
                100          4 (9204.613281)
                98          2 (25704.033203)
                97          1 (31762.785156)
                94          1 (36381.175781)
                93          2 (68955.140625)
                92          2 (35352.859375)
                89          8 (29672.091797)
                88          1 (7623.520020)
                87          3 (5047.374512)
                86          2 (19079.125000)
                85          1 (9905.465820)
                83          2 (39811.714844)
                82          1 (3241.141113)
                81          1 (3889.380859)
                80          1 (7623.680664)
                79          2 (43429.179688)
                78          1 (37736.035156)
                77          2 (35377.710938)
                76          4 (13403.515625)
                75          1 (12109.299805)
                73          1 (5919.844727)
                71          2 (8795.727539)
                66          3 (114295.914062)
                64          1 (3025.241699)
                62          1 (2989.861328)
                61          2 (3414.355469)
                60          4 (90725.953125)
                59          1 (5359.627930)
                58          3 (1088.966919)
                57          5 (137147.031250)
                56          1 (3587.570068)
                55          5 (208570.609375)
                54          2 (214423.765625)
                53          1 (340200.843750)
                52          5 (230749.531250)
                51          1 (133874.281250)
                50          1 (2252.088623)
                49          2 (215123.765625)
                48          3 (173431.406250)
                46          1 (90046.687500)
                45          3 (263011.406250)
                44          6 (131505.703125)
                43          2 (215123.765625)
                42          3 (60605.839844)
                41          4 (229098.500000)
                40          4 (68001.367188)
                39          7 (90959.898438)
                38          2 (170248.343750)
                37          5 (61147.570312)
                36          7 (87202.250000)
                35          4 (65371.917969)
                34          8 (78616.265625)
                33          9 (115612.984375)
                32          7 (74654.929688)
                31          13 (122834.695312)
                30          11 (91329.617188)
                29          11 (104006.757812)
                28          26 (35068.324219)
                27          18 (75446.937500)
                26          18 (80392.742188)
                25          34 (29819.449219)
                24          29 (62464.332031)
                23          11 (22348.607422)
                22          49 (18360.882812)
                21          66 (16662.718750)
                20          105 (7498.951172)
                19          56 (28214.103516)
                18          241 (5432.297852)
                17          139 (10233.596680)
                16          1209 (2778.080811)
                15          160 (8456.880859)
                14          197 (8358.621094)
                13          355 (6013.185059)
                12          776 (4169.137207)
                11          309 (7473.729004)
                10          798 (4023.100342)
                9          815 (3496.145752)
                8          2371 (2118.293701)
                7          287 (6415.223145)
                6          528 (5144.485352)
                5          869 (3187.454346)
                4          1381 (3299.852295)
                3          538 (5472.096191)
                2          2559 (3403.856689)
                1          1068 (3812.146240)
                0          1652 (5129.768555)
        Configurations
            Patch assignment: Static equal number
            Always inserting at top of list for visibility testing (not sorted)
            Recursive pruning enabled for BSP tree traversal
            Patch cache:      Enabled
            Always check all other queues when task stealing (not neighbor scheme)
        Parameters
            Number of processors:    1
            Number of task queues:   1
            Number of tasks / queue: 200
            Area epsilon:            2000.000000
            #inter parallel refine:  5
            #visibility comp / task: 4
            BF epsilon:              0.015000
            Energy convergence:      0.005000
        Iterations to converge:   6 times
        Resource Usage
            Number of patches:            364
            Total number of elements:     17108
            Total number of interactions: 168904
                      completely visible: 81578
                    completely invisible: 33410
                       partially visible: 53916
            Interaction coherence (root interaction not counted)
                   Common for 4 siblings: 74152
                   Common for 3 siblings: 25896
                   Common for 2 siblings: 10846
                   Common for no sibling: 8058
            Avg. elements per patch:      47.0
            Avg. interactions per patch:  464.0
            Avg. interactions per element:9.9
            Number of elements in equivalent uniform mesh: 17083
            Elem(hierarchical)/Elem(uniform): 100.15%
    WATER-SPATIAL
    Using 1 procs on 3 steps of 512 mols
    Other parameters:
            TSTEP = 1.50e-16
            NORDER = 6
            NSAVE = -1
            NRST = 3000
            NPRINT = 3
            NFMC = 0
            CUTOFF = 6.212752

    64 boxes with 1 processors


    TEMPERATURE                =   298.00 K
    DENSITY                    =  0.99800 G/C.C.
    NUMBER OF MOLECULES        =      512
    NUMBER OF PROCESSORS       =        1
    TIME STEP                  = 1.50e-01 SEC
    ORDER USED TO SOLVE F=MA   =        6
    NO. OF TIME STEPS          =        3
    FREQUENCY OF DATA SAVING   =       -1
    FREQUENCY TO WRITE RST FILE=     3000
    xprocs = 1      yprocs = 1      zprocs = 1
    x_inc = 4        y_inc = 4       z_inc = 4
    x_left = 0       y_left = 0      z_left = 0
    SPHERICAL CUTOFF RADIUS    =   6.2128 ANGSTROM
    Error in opening file random.in
    stream
    -------------------------------------------------------------
    STREAM version $Revision: 5.10 $
    -------------------------------------------------------------
    This system uses 8 bytes per array element.
    -------------------------------------------------------------
    Array size = 10000000 (elements), Offset = 0 (elements)
    Memory per array = 76.3 MiB (= 0.1 GiB).
    Total memory required = 228.9 MiB (= 0.2 GiB).
    Each kernel will be executed 10 times.
     The *best* time for each kernel (excluding the first iteration)
     will be used to compute the reported bandwidth.
    -------------------------------------------------------------
    Your clock granularity/precision appears to be 1 microseconds.
    Each test below will take on the order of 140138 microseconds.
       (= 140138 clock ticks)
    Increase the size of the arrays if this shows that
    you are not getting at least 20 clock ticks per test.
    -------------------------------------------------------------
    WARNING -- The above is only a rough guideline.
    For best results, please be sure you know the
    precision of your system timer.
    -------------------------------------------------------------
    Function    Best Rate MB/s  Avg time     Min time     Max time
    Copy:            2871.4     0.056669     0.055722     0.057708
    Scale:           1153.0     0.140100     0.138771     0.143302
    Add:             1259.5     0.190631     0.190546     0.190745
    Triad:           1027.6     0.233805     0.233564     0.235056
    -------------------------------------------------------------
    Solution Validates: avg error less than 1.000000e-13 on all three arrays
    -------------------------------------------------------------
