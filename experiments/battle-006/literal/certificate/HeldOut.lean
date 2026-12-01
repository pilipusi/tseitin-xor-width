import Resolution

set_option maxRecDepth 8192
set_option maxHeartbeats 0

namespace Battle006
open Hunt6

def graphId : Nat := 4650
def edges : List Edge := [(0, 11), (0, 13), (0, 14), (1, 2), (1, 3), (1, 8), (2, 3), (2, 10), (3, 11), (4, 6), (4, 7), (4, 9), (5, 6), (5, 7), (5, 9), (6, 15), (7, 15), (8, 9), (8, 12), (10, 11), (10, 13), (12, 13), (12, 14), (14, 15)]
def pairs : List Edge := [(9, 13)]
def vars : Nat := edges.length + pairs.length
def formula : List Clause :=
  tseitinWithXors 16 edges pairs (fun v => v == 0)

private theorem step0 : Derives vars formula 4 ⟨7, 0⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step1 : Derives vars formula 4 ⟨4, 3⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step2 : Derives vars formula 4 ⟨2, 5⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step3 : Derives vars formula 4 ⟨1, 6⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step4 : Derives vars formula 4 ⟨48, 8⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step5 : Derives vars formula 4 ⟨40, 16⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step6 : Derives vars formula 4 ⟨24, 32⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step7 : Derives vars formula 4 ⟨0, 56⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step8 : Derives vars formula 4 ⟨192, 8⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step9 : Derives vars formula 4 ⟨136, 64⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step10 : Derives vars formula 4 ⟨72, 128⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step11 : Derives vars formula 4 ⟨0, 200⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step12 : Derives vars formula 4 ⟨320, 16⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step13 : Derives vars formula 4 ⟨272, 64⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step14 : Derives vars formula 4 ⟨80, 256⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step15 : Derives vars formula 4 ⟨0, 336⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step16 : Derives vars formula 4 ⟨3072, 512⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step17 : Derives vars formula 4 ⟨2560, 1024⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step18 : Derives vars formula 4 ⟨1536, 2048⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step19 : Derives vars formula 4 ⟨0, 3584⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step20 : Derives vars formula 4 ⟨24576, 4096⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step21 : Derives vars formula 4 ⟨20480, 8192⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step22 : Derives vars formula 4 ⟨12288, 16384⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step23 : Derives vars formula 4 ⟨0, 28672⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step24 : Derives vars formula 4 ⟨36864, 512⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step25 : Derives vars formula 4 ⟨33280, 4096⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step26 : Derives vars formula 4 ⟨4608, 32768⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step27 : Derives vars formula 4 ⟨0, 37376⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step28 : Derives vars formula 4 ⟨73728, 1024⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step29 : Derives vars formula 4 ⟨66560, 8192⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step30 : Derives vars formula 4 ⟨9216, 65536⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step31 : Derives vars formula 4 ⟨0, 74752⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step32 : Derives vars formula 4 ⟨393216, 32⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step33 : Derives vars formula 4 ⟨262176, 131072⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step34 : Derives vars formula 4 ⟨131104, 262144⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step35 : Derives vars formula 4 ⟨0, 393248⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step36 : Derives vars formula 4 ⟨147456, 2048⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step37 : Derives vars formula 4 ⟨133120, 16384⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step38 : Derives vars formula 4 ⟨18432, 131072⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step39 : Derives vars formula 4 ⟨0, 149504⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step40 : Derives vars formula 4 ⟨1572864, 128⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step41 : Derives vars formula 4 ⟨1048704, 524288⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step42 : Derives vars formula 4 ⟨524416, 1048576⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step43 : Derives vars formula 4 ⟨0, 1572992⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step44 : Derives vars formula 4 ⟨524544, 1⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step45 : Derives vars formula 4 ⟨524289, 256⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step46 : Derives vars formula 4 ⟨257, 524288⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step47 : Derives vars formula 4 ⟨0, 524545⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step48 : Derives vars formula 4 ⟨6291456, 262144⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step49 : Derives vars formula 4 ⟨4456448, 2097152⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step50 : Derives vars formula 4 ⟨2359296, 4194304⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step51 : Derives vars formula 4 ⟨0, 6553600⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step52 : Derives vars formula 4 ⟨3145728, 2⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step53 : Derives vars formula 4 ⟨2097154, 1048576⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step54 : Derives vars formula 4 ⟨1048578, 2097152⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step55 : Derives vars formula 4 ⟨0, 3145730⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step56 : Derives vars formula 4 ⟨12582912, 4⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step57 : Derives vars formula 4 ⟨8388612, 4194304⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step58 : Derives vars formula 4 ⟨4194308, 8388608⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step59 : Derives vars formula 4 ⟨0, 12582916⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step60 : Derives vars formula 4 ⟨8454144, 32768⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step61 : Derives vars formula 4 ⟨8421376, 65536⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step62 : Derives vars formula 4 ⟨98304, 8388608⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step63 : Derives vars formula 4 ⟨0, 8486912⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step64 : Derives vars formula 4 ⟨16785408, 512⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step65 : Derives vars formula 4 ⟨16777728, 8192⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step66 : Derives vars formula 4 ⟨8704, 16777216⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step67 : Derives vars formula 4 ⟨0, 16785920⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step68 : Derives vars formula 4 ⟨224, 16⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step5 step8
    (by decide) (by decide) (by decide) (by decide)

private theorem step69 : Derives vars formula 4 ⟨208, 32⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step6 step8
    (by decide) (by decide) (by decide) (by decide)

private theorem step70 : Derives vars formula 4 ⟨176, 64⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step9 step4
    (by decide) (by decide) (by decide) (by decide)

private theorem step71 : Derives vars formula 4 ⟨128, 112⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step9 step7
    (by decide) (by decide) (by decide) (by decide)

private theorem step72 : Derives vars formula 4 ⟨112, 128⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step10 step4
    (by decide) (by decide) (by decide) (by decide)

private theorem step73 : Derives vars formula 4 ⟨64, 176⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step10 step7
    (by decide) (by decide) (by decide) (by decide)

private theorem step74 : Derives vars formula 4 ⟨32, 208⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step5 step11
    (by decide) (by decide) (by decide) (by decide)

private theorem step75 : Derives vars formula 4 ⟨16, 224⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step6 step11
    (by decide) (by decide) (by decide) (by decide)

private theorem step76 : Derives vars formula 4 ⟨57344, 512⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step24 step20
    (by decide) (by decide) (by decide) (by decide)

private theorem step77 : Derives vars formula 4 ⟨32768, 25088⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step24 step23
    (by decide) (by decide) (by decide) (by decide)

private theorem step78 : Derives vars formula 4 ⟨49664, 8192⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step21 step25
    (by decide) (by decide) (by decide) (by decide)

private theorem step79 : Derives vars formula 4 ⟨41472, 16384⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step22 step25
    (by decide) (by decide) (by decide) (by decide)

private theorem step80 : Derives vars formula 4 ⟨25088, 32768⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step26 step20
    (by decide) (by decide) (by decide) (by decide)

private theorem step81 : Derives vars formula 4 ⟨512, 57344⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step26 step23
    (by decide) (by decide) (by decide) (by decide)

private theorem step82 : Derives vars formula 4 ⟨16384, 41472⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step21 step27
    (by decide) (by decide) (by decide) (by decide)

private theorem step83 : Derives vars formula 4 ⟨8192, 49664⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step22 step27
    (by decide) (by decide) (by decide) (by decide)

private theorem step84 : Derives vars formula 4 ⟨75776, 512⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step16 step28
    (by decide) (by decide) (by decide) (by decide)

private theorem step85 : Derives vars formula 4 ⟨74240, 2048⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step18 step28
    (by decide) (by decide) (by decide) (by decide)

private theorem step86 : Derives vars formula 4 ⟨68096, 8192⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step29 step17
    (by decide) (by decide) (by decide) (by decide)

private theorem step87 : Derives vars formula 4 ⟨65536, 10752⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step29 step19
    (by decide) (by decide) (by decide) (by decide)

private theorem step88 : Derives vars formula 4 ⟨10752, 65536⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step30 step17
    (by decide) (by decide) (by decide) (by decide)

private theorem step89 : Derives vars formula 4 ⟨8192, 68096⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step30 step19
    (by decide) (by decide) (by decide) (by decide)

private theorem step90 : Derives vars formula 4 ⟨2048, 74240⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step16 step31
    (by decide) (by decide) (by decide) (by decide)

private theorem step91 : Derives vars formula 4 ⟨512, 75776⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step18 step31
    (by decide) (by decide) (by decide) (by decide)

private theorem step92 : Derives vars formula 4 ⟨278560, 2048⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step36 step33
    (by decide) (by decide) (by decide) (by decide)

private theorem step93 : Derives vars formula 4 ⟨16384, 264224⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step36 step35
    (by decide) (by decide) (by decide) (by decide)

private theorem step94 : Derives vars formula 4 ⟨264224, 16384⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step37 step33
    (by decide) (by decide) (by decide) (by decide)

private theorem step95 : Derives vars formula 4 ⟨2048, 278560⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step37 step35
    (by decide) (by decide) (by decide) (by decide)

private theorem step96 : Derives vars formula 4 ⟨280576, 32⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step32 step38
    (by decide) (by decide) (by decide) (by decide)

private theorem step97 : Derives vars formula 4 ⟨18464, 262144⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step34 step38
    (by decide) (by decide) (by decide) (by decide)

private theorem step98 : Derives vars formula 4 ⟨262144, 18464⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step32 step39
    (by decide) (by decide) (by decide) (by decide)

private theorem step99 : Derives vars formula 4 ⟨32, 280576⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step34 step39
    (by decide) (by decide) (by decide) (by decide)

private theorem step100 : Derives vars formula 4 ⟨1048960, 1⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step44 step41
    (by decide) (by decide) (by decide) (by decide)

private theorem step101 : Derives vars formula 4 ⟨256, 1048705⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step44 step43
    (by decide) (by decide) (by decide) (by decide)

private theorem step102 : Derives vars formula 4 ⟨1048705, 256⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step45 step41
    (by decide) (by decide) (by decide) (by decide)

private theorem step103 : Derives vars formula 4 ⟨1, 1048960⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step45 step43
    (by decide) (by decide) (by decide) (by decide)

private theorem step104 : Derives vars formula 4 ⟨1048833, 128⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step40 step46
    (by decide) (by decide) (by decide) (by decide)

private theorem step105 : Derives vars formula 4 ⟨385, 1048576⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step42 step46
    (by decide) (by decide) (by decide) (by decide)

private theorem step106 : Derives vars formula 4 ⟨1048576, 385⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step40 step47
    (by decide) (by decide) (by decide) (by decide)

private theorem step107 : Derives vars formula 4 ⟨128, 1048833⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step42 step47
    (by decide) (by decide) (by decide) (by decide)

private theorem step108 : Derives vars formula 4 ⟨3145733, 0⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step0 step52
    (by decide) (by decide) (by decide) (by decide)

private theorem step109 : Derives vars formula 4 ⟨3145728, 5⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step2 step52
    (by decide) (by decide) (by decide) (by decide)

private theorem step110 : Derives vars formula 4 ⟨2097156, 1048577⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step53 step1
    (by decide) (by decide) (by decide) (by decide)

private theorem step111 : Derives vars formula 4 ⟨2097153, 1048580⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step53 step3
    (by decide) (by decide) (by decide) (by decide)

private theorem step112 : Derives vars formula 4 ⟨1048580, 2097153⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step54 step1
    (by decide) (by decide) (by decide) (by decide)

private theorem step113 : Derives vars formula 4 ⟨1048577, 2097156⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step54 step3
    (by decide) (by decide) (by decide) (by decide)

private theorem step114 : Derives vars formula 4 ⟨5, 3145728⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step0 step55
    (by decide) (by decide) (by decide) (by decide)

private theorem step115 : Derives vars formula 4 ⟨0, 3145733⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step2 step55
    (by decide) (by decide) (by decide) (by decide)

private theorem step116 : Derives vars formula 4 ⟨10747904, 4⟩ :=
  Derives.checkedStep (pivot := ⟨22, by decide⟩) step56 step50
    (by decide) (by decide) (by decide) (by decide)

private theorem step117 : Derives vars formula 4 ⟨8388608, 2359300⟩ :=
  Derives.checkedStep (pivot := ⟨22, by decide⟩) step56 step51
    (by decide) (by decide) (by decide) (by decide)

private theorem step118 : Derives vars formula 4 ⟨10485764, 262144⟩ :=
  Derives.checkedStep (pivot := ⟨22, by decide⟩) step48 step57
    (by decide) (by decide) (by decide) (by decide)

private theorem step119 : Derives vars formula 4 ⟨8650756, 2097152⟩ :=
  Derives.checkedStep (pivot := ⟨22, by decide⟩) step49 step57
    (by decide) (by decide) (by decide) (by decide)

private theorem step120 : Derives vars formula 4 ⟨2359300, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨22, by decide⟩) step58 step50
    (by decide) (by decide) (by decide) (by decide)

private theorem step121 : Derives vars formula 4 ⟨4, 10747904⟩ :=
  Derives.checkedStep (pivot := ⟨22, by decide⟩) step58 step51
    (by decide) (by decide) (by decide) (by decide)

private theorem step122 : Derives vars formula 4 ⟨2097152, 8650756⟩ :=
  Derives.checkedStep (pivot := ⟨22, by decide⟩) step48 step59
    (by decide) (by decide) (by decide) (by decide)

private theorem step123 : Derives vars formula 4 ⟨262144, 10485764⟩ :=
  Derives.checkedStep (pivot := ⟨22, by decide⟩) step49 step59
    (by decide) (by decide) (by decide) (by decide)

private theorem step124 : Derives vars formula 4 ⟨224, 256⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step14 step68
    (by decide) (by decide) (by decide) (by decide)

private theorem step125 : Derives vars formula 4 ⟨448, 32⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step69 step12
    (by decide) (by decide) (by decide) (by decide)

private theorem step126 : Derives vars formula 4 ⟨160, 320⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step70 step15
    (by decide) (by decide) (by decide) (by decide)

private theorem step127 : Derives vars formula 4 ⟨384, 96⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step13 step71
    (by decide) (by decide) (by decide) (by decide)

private theorem step128 : Derives vars formula 4 ⟨352, 128⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step72 step12
    (by decide) (by decide) (by decide) (by decide)

private theorem step129 : Derives vars formula 4 ⟨64, 416⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step14 step73
    (by decide) (by decide) (by decide) (by decide)

private theorem step130 : Derives vars formula 4 ⟨288, 192⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step13 step74
    (by decide) (by decide) (by decide) (by decide)

private theorem step131 : Derives vars formula 4 ⟨0, 480⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step75 step15
    (by decide) (by decide) (by decide) (by decide)

private theorem step132 : Derives vars formula 4 ⟨57344, 16777216⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step66 step76
    (by decide) (by decide) (by decide) (by decide)

private theorem step133 : Derives vars formula 4 ⟨16809984, 24576⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step65 step77
    (by decide) (by decide) (by decide) (by decide)

private theorem step134 : Derives vars formula 4 ⟨49152, 16785408⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step78 step67
    (by decide) (by decide) (by decide) (by decide)

private theorem step135 : Derives vars formula 4 ⟨16818176, 16384⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step79 step64
    (by decide) (by decide) (by decide) (by decide)

private theorem step136 : Derives vars formula 4 ⟨16801792, 32768⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step80 step64
    (by decide) (by decide) (by decide) (by decide)

private theorem step137 : Derives vars formula 4 ⟨512, 16826368⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step66 step81
    (by decide) (by decide) (by decide) (by decide)

private theorem step138 : Derives vars formula 4 ⟨16793600, 40960⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step65 step82
    (by decide) (by decide) (by decide) (by decide)

private theorem step139 : Derives vars formula 4 ⟨0, 16826880⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step83 step67
    (by decide) (by decide) (by decide) (by decide)

private theorem step140 : Derives vars formula 4 ⟨75776, 16777216⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step66 step84
    (by decide) (by decide) (by decide) (by decide)

private theorem step141 : Derives vars formula 4 ⟨16850944, 2048⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step85 step64
    (by decide) (by decide) (by decide) (by decide)

private theorem step142 : Derives vars formula 4 ⟨67584, 16785408⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step86 step67
    (by decide) (by decide) (by decide) (by decide)

private theorem step143 : Derives vars formula 4 ⟨16842752, 10240⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step65 step87
    (by decide) (by decide) (by decide) (by decide)

private theorem step144 : Derives vars formula 4 ⟨16787456, 65536⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step88 step64
    (by decide) (by decide) (by decide) (by decide)

private theorem step145 : Derives vars formula 4 ⟨8192, 16844800⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step66 step89
    (by decide) (by decide) (by decide) (by decide)

private theorem step146 : Derives vars formula 4 ⟨16779264, 73728⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step65 step90
    (by decide) (by decide) (by decide) (by decide)

private theorem step147 : Derives vars formula 4 ⟨0, 16852992⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step91 step67
    (by decide) (by decide) (by decide) (by decide)

private theorem step148 : Derives vars formula 4 ⟨160, 256⟩ :=
  Derives.checkedStep (pivot := ⟨6, by decide⟩) step124 step126
    (by decide) (by decide) (by decide) (by decide)

private theorem step149 : Derives vars formula 4 ⟨384, 32⟩ :=
  Derives.checkedStep (pivot := ⟨6, by decide⟩) step125 step127
    (by decide) (by decide) (by decide) (by decide)

private theorem step150 : Derives vars formula 4 ⟨288, 128⟩ :=
  Derives.checkedStep (pivot := ⟨6, by decide⟩) step128 step130
    (by decide) (by decide) (by decide) (by decide)

private theorem step151 : Derives vars formula 4 ⟨0, 416⟩ :=
  Derives.checkedStep (pivot := ⟨6, by decide⟩) step129 step131
    (by decide) (by decide) (by decide) (by decide)

private theorem step152 : Derives vars formula 4 ⟨49152, 16777216⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step132 step134
    (by decide) (by decide) (by decide) (by decide)

private theorem step153 : Derives vars formula 4 ⟨16809984, 16384⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step135 step133
    (by decide) (by decide) (by decide) (by decide)

private theorem step154 : Derives vars formula 4 ⟨16793600, 32768⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step136 step138
    (by decide) (by decide) (by decide) (by decide)

private theorem step155 : Derives vars formula 4 ⟨0, 16826368⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step137 step139
    (by decide) (by decide) (by decide) (by decide)

private theorem step156 : Derives vars formula 4 ⟨67584, 16777216⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step140 step142
    (by decide) (by decide) (by decide) (by decide)

private theorem step157 : Derives vars formula 4 ⟨16842752, 2048⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step141 step143
    (by decide) (by decide) (by decide) (by decide)

private theorem step158 : Derives vars formula 4 ⟨16779264, 65536⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step144 step146
    (by decide) (by decide) (by decide) (by decide)

private theorem step159 : Derives vars formula 4 ⟨0, 16844800⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step145 step147
    (by decide) (by decide) (by decide) (by decide)

private theorem step160 : Derives vars formula 4 ⟨1048736, 1⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step100 step148
    (by decide) (by decide) (by decide) (by decide)

private theorem step161 : Derives vars formula 4 ⟨161, 1048576⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step105 step148
    (by decide) (by decide) (by decide) (by decide)

private theorem step162 : Derives vars formula 4 ⟨256, 1048609⟩ :=
  Derives.checkedStep (pivot := ⟨7, by decide⟩) step149 step101
    (by decide) (by decide) (by decide) (by decide)

private theorem step163 : Derives vars formula 4 ⟨1048833, 32⟩ :=
  Derives.checkedStep (pivot := ⟨7, by decide⟩) step149 step104
    (by decide) (by decide) (by decide) (by decide)

private theorem step164 : Derives vars formula 4 ⟨33, 1048704⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step150 step103
    (by decide) (by decide) (by decide) (by decide)

private theorem step165 : Derives vars formula 4 ⟨1048608, 129⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step150 step106
    (by decide) (by decide) (by decide) (by decide)

private theorem step166 : Derives vars formula 4 ⟨1048577, 288⟩ :=
  Derives.checkedStep (pivot := ⟨7, by decide⟩) step102 step151
    (by decide) (by decide) (by decide) (by decide)

private theorem step167 : Derives vars formula 4 ⟨0, 1048865⟩ :=
  Derives.checkedStep (pivot := ⟨7, by decide⟩) step107 step151
    (by decide) (by decide) (by decide) (by decide)

private theorem step168 : Derives vars formula 4 ⟨8470528, 16777216⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step152 step60
    (by decide) (by decide) (by decide) (by decide)

private theorem step169 : Derives vars formula 4 ⟨16384, 25231360⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step152 step63
    (by decide) (by decide) (by decide) (by decide)

private theorem step170 : Derives vars formula 4 ⟨25231360, 16384⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step153 step60
    (by decide) (by decide) (by decide) (by decide)

private theorem step171 : Derives vars formula 4 ⟨16777216, 8470528⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step153 step63
    (by decide) (by decide) (by decide) (by decide)

private theorem step172 : Derives vars formula 4 ⟨25182208, 65536⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step61 step154
    (by decide) (by decide) (by decide) (by decide)

private theorem step173 : Derives vars formula 4 ⟨16859136, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step62 step154
    (by decide) (by decide) (by decide) (by decide)

private theorem step174 : Derives vars formula 4 ⟨8388608, 16859136⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step61 step155
    (by decide) (by decide) (by decide) (by decide)

private theorem step175 : Derives vars formula 4 ⟨65536, 25182208⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step62 step155
    (by decide) (by decide) (by decide) (by decide)

private theorem step176 : Derives vars formula 4 ⟨33, 1048576⟩ :=
  Derives.checkedStep (pivot := ⟨7, by decide⟩) step161 step164
    (by decide) (by decide) (by decide) (by decide)

private theorem step177 : Derives vars formula 4 ⟨1048608, 1⟩ :=
  Derives.checkedStep (pivot := ⟨7, by decide⟩) step160 step165
    (by decide) (by decide) (by decide) (by decide)

private theorem step178 : Derives vars formula 4 ⟨1048577, 32⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step163 step166
    (by decide) (by decide) (by decide) (by decide)

private theorem step179 : Derives vars formula 4 ⟨0, 1048609⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step162 step167
    (by decide) (by decide) (by decide) (by decide)

private theorem step180 : Derives vars formula 4 ⟨8470528, 2048⟩ :=
  Derives.checkedStep (pivot := ⟨24, by decide⟩) step157 step168
    (by decide) (by decide) (by decide) (by decide)

private theorem step181 : Derives vars formula 4 ⟨18432, 25165824⟩ :=
  Derives.checkedStep (pivot := ⟨16, by decide⟩) step156 step169
    (by decide) (by decide) (by decide) (by decide)

private theorem step182 : Derives vars formula 4 ⟨25167872, 16384⟩ :=
  Derives.checkedStep (pivot := ⟨16, by decide⟩) step170 step158
    (by decide) (by decide) (by decide) (by decide)

private theorem step183 : Derives vars formula 4 ⟨16777216, 8407040⟩ :=
  Derives.checkedStep (pivot := ⟨16, by decide⟩) step157 step171
    (by decide) (by decide) (by decide) (by decide)

private theorem step184 : Derives vars formula 4 ⟨8404992, 67584⟩ :=
  Derives.checkedStep (pivot := ⟨24, by decide⟩) step172 step159
    (by decide) (by decide) (by decide) (by decide)

private theorem step185 : Derives vars formula 4 ⟨16795648, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨16, by decide⟩) step173 step158
    (by decide) (by decide) (by decide) (by decide)

private theorem step186 : Derives vars formula 4 ⟨8390656, 16793600⟩ :=
  Derives.checkedStep (pivot := ⟨16, by decide⟩) step156 step174
    (by decide) (by decide) (by decide) (by decide)

private theorem step187 : Derives vars formula 4 ⟨0, 25184256⟩ :=
  Derives.checkedStep (pivot := ⟨16, by decide⟩) step175 step159
    (by decide) (by decide) (by decide) (by decide)

private theorem step188 : Derives vars formula 4 ⟨2097189, 0⟩ :=
  Derives.checkedStep (pivot := ⟨20, by decide⟩) step108 step176
    (by decide) (by decide) (by decide) (by decide)

private theorem step189 : Derives vars formula 4 ⟨33, 2097156⟩ :=
  Derives.checkedStep (pivot := ⟨20, by decide⟩) step113 step176
    (by decide) (by decide) (by decide) (by decide)

private theorem step190 : Derives vars formula 4 ⟨2097188, 1⟩ :=
  Derives.checkedStep (pivot := ⟨20, by decide⟩) step177 step110
    (by decide) (by decide) (by decide) (by decide)

private theorem step191 : Derives vars formula 4 ⟨32, 2097157⟩ :=
  Derives.checkedStep (pivot := ⟨20, by decide⟩) step177 step115
    (by decide) (by decide) (by decide) (by decide)

private theorem step192 : Derives vars formula 4 ⟨3145728, 36⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step178 step109
    (by decide) (by decide) (by decide) (by decide)

private theorem step193 : Derives vars formula 4 ⟨1048580, 2097184⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step178 step112
    (by decide) (by decide) (by decide) (by decide)

private theorem step194 : Derives vars formula 4 ⟨2097152, 1048612⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step111 step179
    (by decide) (by decide) (by decide) (by decide)

private theorem step195 : Derives vars formula 4 ⟨4, 3145760⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step114 step179
    (by decide) (by decide) (by decide) (by decide)

private theorem step196 : Derives vars formula 4 ⟨8404992, 2048⟩ :=
  Derives.checkedStep (pivot := ⟨16, by decide⟩) step180 step184
    (by decide) (by decide) (by decide) (by decide)

private theorem step197 : Derives vars formula 4 ⟨18432, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨24, by decide⟩) step185 step181
    (by decide) (by decide) (by decide) (by decide)

private theorem step198 : Derives vars formula 4 ⟨8390656, 16384⟩ :=
  Derives.checkedStep (pivot := ⟨24, by decide⟩) step182 step186
    (by decide) (by decide) (by decide) (by decide)

private theorem step199 : Derives vars formula 4 ⟨0, 8407040⟩ :=
  Derives.checkedStep (pivot := ⟨24, by decide⟩) step183 step187
    (by decide) (by decide) (by decide) (by decide)

private theorem step200 : Derives vars formula 4 ⟨2097188, 0⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step188 step190
    (by decide) (by decide) (by decide) (by decide)

private theorem step201 : Derives vars formula 4 ⟨32, 2097156⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step189 step191
    (by decide) (by decide) (by decide) (by decide)

private theorem step202 : Derives vars formula 4 ⟨2097152, 36⟩ :=
  Derives.checkedStep (pivot := ⟨20, by decide⟩) step192 step194
    (by decide) (by decide) (by decide) (by decide)

private theorem step203 : Derives vars formula 4 ⟨4, 2097184⟩ :=
  Derives.checkedStep (pivot := ⟨20, by decide⟩) step193 step195
    (by decide) (by decide) (by decide) (by decide)

private theorem step204 : Derives vars formula 4 ⟨8667136, 32⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step96 step196
    (by decide) (by decide) (by decide) (by decide)

private theorem step205 : Derives vars formula 4 ⟨8405024, 262144⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step97 step196
    (by decide) (by decide) (by decide) (by decide)

private theorem step206 : Derives vars formula 4 ⟨278560, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step197 step92
    (by decide) (by decide) (by decide) (by decide)

private theorem step207 : Derives vars formula 4 ⟨16384, 8650784⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step197 step93
    (by decide) (by decide) (by decide) (by decide)

private theorem step208 : Derives vars formula 4 ⟨8650752, 16416⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step198 step98
    (by decide) (by decide) (by decide) (by decide)

private theorem step209 : Derives vars formula 4 ⟨8388640, 278528⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step198 step99
    (by decide) (by decide) (by decide) (by decide)

private theorem step210 : Derives vars formula 4 ⟨262176, 8404992⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step94 step199
    (by decide) (by decide) (by decide) (by decide)

private theorem step211 : Derives vars formula 4 ⟨0, 8667168⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step95 step199
    (by decide) (by decide) (by decide) (by decide)

private theorem step212 : Derives vars formula 4 ⟨10747936, 0⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step200 step116
    (by decide) (by decide) (by decide) (by decide)

private theorem step213 : Derives vars formula 4 ⟨2097184, 8650752⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step200 step122
    (by decide) (by decide) (by decide) (by decide)

private theorem step214 : Derives vars formula 4 ⟨8650784, 2097152⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step119 step201
    (by decide) (by decide) (by decide) (by decide)

private theorem step215 : Derives vars formula 4 ⟨32, 10747904⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step121 step201
    (by decide) (by decide) (by decide) (by decide)

private theorem step216 : Derives vars formula 4 ⟨10485760, 262176⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step118 step202
    (by decide) (by decide) (by decide) (by decide)

private theorem step217 : Derives vars formula 4 ⟨2359296, 8388640⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step120 step202
    (by decide) (by decide) (by decide) (by decide)

private theorem step218 : Derives vars formula 4 ⟨8388608, 2359328⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step203 step117
    (by decide) (by decide) (by decide) (by decide)

private theorem step219 : Derives vars formula 4 ⟨262144, 10485792⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step203 step123
    (by decide) (by decide) (by decide) (by decide)

private theorem step220 : Derives vars formula 4 ⟨8650752, 32⟩ :=
  Derives.checkedStep (pivot := ⟨14, by decide⟩) step204 step208
    (by decide) (by decide) (by decide) (by decide)

private theorem step221 : Derives vars formula 4 ⟨8388640, 262144⟩ :=
  Derives.checkedStep (pivot := ⟨14, by decide⟩) step205 step209
    (by decide) (by decide) (by decide) (by decide)

private theorem step222 : Derives vars formula 4 ⟨262176, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨14, by decide⟩) step206 step210
    (by decide) (by decide) (by decide) (by decide)

private theorem step223 : Derives vars formula 4 ⟨0, 8650784⟩ :=
  Derives.checkedStep (pivot := ⟨14, by decide⟩) step207 step211
    (by decide) (by decide) (by decide) (by decide)

private theorem step224 : Derives vars formula 4 ⟨8650784, 0⟩ :=
  Derives.checkedStep (pivot := ⟨21, by decide⟩) step212 step214
    (by decide) (by decide) (by decide) (by decide)

private theorem step225 : Derives vars formula 4 ⟨32, 8650752⟩ :=
  Derives.checkedStep (pivot := ⟨21, by decide⟩) step213 step215
    (by decide) (by decide) (by decide) (by decide)

private theorem step226 : Derives vars formula 4 ⟨8388608, 262176⟩ :=
  Derives.checkedStep (pivot := ⟨21, by decide⟩) step216 step218
    (by decide) (by decide) (by decide) (by decide)

private theorem step227 : Derives vars formula 4 ⟨262144, 8388640⟩ :=
  Derives.checkedStep (pivot := ⟨21, by decide⟩) step217 step219
    (by decide) (by decide) (by decide) (by decide)

private theorem step228 : Derives vars formula 4 ⟨8650752, 0⟩ :=
  Derives.checkedStep (pivot := ⟨5, by decide⟩) step224 step220
    (by decide) (by decide) (by decide) (by decide)

private theorem step229 : Derives vars formula 4 ⟨32, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨18, by decide⟩) step222 step225
    (by decide) (by decide) (by decide) (by decide)

private theorem step230 : Derives vars formula 4 ⟨8388608, 262144⟩ :=
  Derives.checkedStep (pivot := ⟨5, by decide⟩) step221 step226
    (by decide) (by decide) (by decide) (by decide)

private theorem step231 : Derives vars formula 4 ⟨0, 8388640⟩ :=
  Derives.checkedStep (pivot := ⟨18, by decide⟩) step227 step223
    (by decide) (by decide) (by decide) (by decide)

private theorem step232 : Derives vars formula 4 ⟨8388608, 0⟩ :=
  Derives.checkedStep (pivot := ⟨18, by decide⟩) step228 step230
    (by decide) (by decide) (by decide) (by decide)

private theorem step233 : Derives vars formula 4 ⟨0, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨5, by decide⟩) step229 step231
    (by decide) (by decide) (by decide) (by decide)

private theorem step234 : Derives vars formula 4 ⟨0, 0⟩ :=
  Derives.checkedStep (pivot := ⟨23, by decide⟩) step232 step233
    (by decide) (by decide) (by decide) (by decide)

theorem heldOutWidthFour : Derives vars formula 4 emptyClause := step234

#print axioms heldOutWidthFour

end Battle006
