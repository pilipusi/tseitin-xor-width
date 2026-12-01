import Resolution

set_option maxRecDepth 8192
set_option maxHeartbeats 0

namespace Battle006NoCross
open Hunt6

def graphId : Nat := 627
def edges : List Edge := [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 12), (2, 14), (3, 14), (4, 6), (4, 7), (5, 6), (5, 7), (5, 12), (6, 7), (8, 10), (8, 11), (8, 15), (9, 10), (9, 11), (9, 13), (10, 11), (12, 13), (13, 15), (14, 15)]
def pairs : List Edge := [(0, 21)]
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

private theorem step8 : Derives vars formula 4 ⟨72, 1⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step9 : Derives vars formula 4 ⟨65, 8⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step10 : Derives vars formula 4 ⟨9, 64⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step11 : Derives vars formula 4 ⟨0, 73⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step12 : Derives vars formula 4 ⟨144, 2⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step13 : Derives vars formula 4 ⟨130, 16⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step14 : Derives vars formula 4 ⟨18, 128⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step15 : Derives vars formula 4 ⟨0, 146⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step16 : Derives vars formula 4 ⟨768, 4⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step17 : Derives vars formula 4 ⟨516, 256⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step18 : Derives vars formula 4 ⟨260, 512⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step19 : Derives vars formula 4 ⟨0, 772⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step20 : Derives vars formula 4 ⟨6144, 1024⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step21 : Derives vars formula 4 ⟨5120, 2048⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step22 : Derives vars formula 4 ⟨3072, 4096⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step23 : Derives vars formula 4 ⟨0, 7168⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step24 : Derives vars formula 4 ⟨9216, 256⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step25 : Derives vars formula 4 ⟨8448, 1024⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step26 : Derives vars formula 4 ⟨1280, 8192⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step27 : Derives vars formula 4 ⟨0, 9472⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step28 : Derives vars formula 4 ⟨10240, 512⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step29 : Derives vars formula 4 ⟨8704, 2048⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step30 : Derives vars formula 4 ⟨2560, 8192⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step31 : Derives vars formula 4 ⟨0, 10752⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step32 : Derives vars formula 4 ⟨98304, 16384⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step33 : Derives vars formula 4 ⟨81920, 32768⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step34 : Derives vars formula 4 ⟨49152, 65536⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step35 : Derives vars formula 4 ⟨0, 114688⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step36 : Derives vars formula 4 ⟨786432, 131072⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step37 : Derives vars formula 4 ⟨655360, 262144⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step38 : Derives vars formula 4 ⟨393216, 524288⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step39 : Derives vars formula 4 ⟨0, 917504⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step40 : Derives vars formula 4 ⟨1179648, 16384⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step41 : Derives vars formula 4 ⟨1064960, 131072⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step42 : Derives vars formula 4 ⟨147456, 1048576⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step43 : Derives vars formula 4 ⟨0, 1196032⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step44 : Derives vars formula 4 ⟨1310720, 32768⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step45 : Derives vars formula 4 ⟨1081344, 262144⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step46 : Derives vars formula 4 ⟨294912, 1048576⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step47 : Derives vars formula 4 ⟨0, 1343488⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step48 : Derives vars formula 4 ⟨2101248, 32⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step49 : Derives vars formula 4 ⟨2097184, 4096⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step50 : Derives vars formula 4 ⟨4128, 2097152⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step51 : Derives vars formula 4 ⟨0, 2101280⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step52 : Derives vars formula 4 ⟨6291456, 524288⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step53 : Derives vars formula 4 ⟨4718592, 2097152⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step54 : Derives vars formula 4 ⟨2621440, 4194304⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step55 : Derives vars formula 4 ⟨0, 6815744⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step56 : Derives vars formula 4 ⟨8388736, 64⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step57 : Derives vars formula 4 ⟨8388672, 128⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step58 : Derives vars formula 4 ⟨192, 8388608⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step59 : Derives vars formula 4 ⟨0, 8388800⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step60 : Derives vars formula 4 ⟨12582912, 65536⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step61 : Derives vars formula 4 ⟨8454144, 4194304⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step62 : Derives vars formula 4 ⟨4259840, 8388608⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step63 : Derives vars formula 4 ⟨0, 12648448⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step64 : Derives vars formula 4 ⟨168, 2⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step12 step5
    (by decide) (by decide) (by decide) (by decide)

private theorem step65 : Derives vars formula 4 ⟨128, 42⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step12 step7
    (by decide) (by decide) (by decide) (by decide)

private theorem step66 : Derives vars formula 4 ⟨162, 8⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step4 step13
    (by decide) (by decide) (by decide) (by decide)

private theorem step67 : Derives vars formula 4 ⟨138, 32⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step6 step13
    (by decide) (by decide) (by decide) (by decide)

private theorem step68 : Derives vars formula 4 ⟨42, 128⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step14 step5
    (by decide) (by decide) (by decide) (by decide)

private theorem step69 : Derives vars formula 4 ⟨2, 168⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step14 step7
    (by decide) (by decide) (by decide) (by decide)

private theorem step70 : Derives vars formula 4 ⟨32, 138⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step4 step15
    (by decide) (by decide) (by decide) (by decide)

private theorem step71 : Derives vars formula 4 ⟨8, 162⟩ :=
  Derives.checkedStep (pivot := ⟨4, by decide⟩) step6 step15
    (by decide) (by decide) (by decide) (by decide)

private theorem step72 : Derives vars formula 4 ⟨9728, 4⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step16 step24
    (by decide) (by decide) (by decide) (by decide)

private theorem step73 : Derives vars formula 4 ⟨9220, 512⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step18 step24
    (by decide) (by decide) (by decide) (by decide)

private theorem step74 : Derives vars formula 4 ⟨8708, 1024⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step25 step17
    (by decide) (by decide) (by decide) (by decide)

private theorem step75 : Derives vars formula 4 ⟨8192, 1540⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step25 step19
    (by decide) (by decide) (by decide) (by decide)

private theorem step76 : Derives vars formula 4 ⟨1540, 8192⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step26 step17
    (by decide) (by decide) (by decide) (by decide)

private theorem step77 : Derives vars formula 4 ⟨1024, 8708⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step26 step19
    (by decide) (by decide) (by decide) (by decide)

private theorem step78 : Derives vars formula 4 ⟨512, 9220⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step16 step27
    (by decide) (by decide) (by decide) (by decide)

private theorem step79 : Derives vars formula 4 ⟨4, 9728⟩ :=
  Derives.checkedStep (pivot := ⟨8, by decide⟩) step18 step27
    (by decide) (by decide) (by decide) (by decide)

private theorem step80 : Derives vars formula 4 ⟨1835008, 16384⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step40 step36
    (by decide) (by decide) (by decide) (by decide)

private theorem step81 : Derives vars formula 4 ⟨1048576, 802816⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step40 step39
    (by decide) (by decide) (by decide) (by decide)

private theorem step82 : Derives vars formula 4 ⟨1589248, 262144⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step37 step41
    (by decide) (by decide) (by decide) (by decide)

private theorem step83 : Derives vars formula 4 ⟨1327104, 524288⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step38 step41
    (by decide) (by decide) (by decide) (by decide)

private theorem step84 : Derives vars formula 4 ⟨802816, 1048576⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step42 step36
    (by decide) (by decide) (by decide) (by decide)

private theorem step85 : Derives vars formula 4 ⟨16384, 1835008⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step42 step39
    (by decide) (by decide) (by decide) (by decide)

private theorem step86 : Derives vars formula 4 ⟨524288, 1327104⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step37 step43
    (by decide) (by decide) (by decide) (by decide)

private theorem step87 : Derives vars formula 4 ⟨262144, 1589248⟩ :=
  Derives.checkedStep (pivot := ⟨17, by decide⟩) step38 step43
    (by decide) (by decide) (by decide) (by decide)

private theorem step88 : Derives vars formula 4 ⟨1376256, 16384⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step32 step44
    (by decide) (by decide) (by decide) (by decide)

private theorem step89 : Derives vars formula 4 ⟨1327104, 65536⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step34 step44
    (by decide) (by decide) (by decide) (by decide)

private theorem step90 : Derives vars formula 4 ⟨1130496, 262144⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step45 step33
    (by decide) (by decide) (by decide) (by decide)

private theorem step91 : Derives vars formula 4 ⟨1048576, 344064⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step45 step35
    (by decide) (by decide) (by decide) (by decide)

private theorem step92 : Derives vars formula 4 ⟨344064, 1048576⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step46 step33
    (by decide) (by decide) (by decide) (by decide)

private theorem step93 : Derives vars formula 4 ⟨262144, 1130496⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step46 step35
    (by decide) (by decide) (by decide) (by decide)

private theorem step94 : Derives vars formula 4 ⟨65536, 1327104⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step32 step47
    (by decide) (by decide) (by decide) (by decide)

private theorem step95 : Derives vars formula 4 ⟨16384, 1376256⟩ :=
  Derives.checkedStep (pivot := ⟨15, by decide⟩) step34 step47
    (by decide) (by decide) (by decide) (by decide)

private theorem step96 : Derives vars formula 4 ⟨2100224, 32⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step48 step22
    (by decide) (by decide) (by decide) (by decide)

private theorem step97 : Derives vars formula 4 ⟨2097152, 3104⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step48 step23
    (by decide) (by decide) (by decide) (by decide)

private theorem step98 : Derives vars formula 4 ⟨2099232, 1024⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step20 step49
    (by decide) (by decide) (by decide) (by decide)

private theorem step99 : Derives vars formula 4 ⟨2098208, 2048⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step21 step49
    (by decide) (by decide) (by decide) (by decide)

private theorem step100 : Derives vars formula 4 ⟨3104, 2097152⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step50 step22
    (by decide) (by decide) (by decide) (by decide)

private theorem step101 : Derives vars formula 4 ⟨32, 2100224⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step50 step23
    (by decide) (by decide) (by decide) (by decide)

private theorem step102 : Derives vars formula 4 ⟨2048, 2098208⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step20 step51
    (by decide) (by decide) (by decide) (by decide)

private theorem step103 : Derives vars formula 4 ⟨1024, 2099232⟩ :=
  Derives.checkedStep (pivot := ⟨12, by decide⟩) step21 step51
    (by decide) (by decide) (by decide) (by decide)

private theorem step104 : Derives vars formula 4 ⟨8388744, 1⟩ :=
  Derives.checkedStep (pivot := ⟨6, by decide⟩) step8 step56
    (by decide) (by decide) (by decide) (by decide)

private theorem step105 : Derives vars formula 4 ⟨8388737, 8⟩ :=
  Derives.checkedStep (pivot := ⟨6, by decide⟩) step9 step56
    (by decide) (by decide) (by decide) (by decide)

private theorem step106 : Derives vars formula 4 ⟨8388617, 128⟩ :=
  Derives.checkedStep (pivot := ⟨6, by decide⟩) step57 step10
    (by decide) (by decide) (by decide) (by decide)

private theorem step107 : Derives vars formula 4 ⟨8388608, 137⟩ :=
  Derives.checkedStep (pivot := ⟨6, by decide⟩) step57 step11
    (by decide) (by decide) (by decide) (by decide)

private theorem step108 : Derives vars formula 4 ⟨137, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨6, by decide⟩) step58 step10
    (by decide) (by decide) (by decide) (by decide)

private theorem step109 : Derives vars formula 4 ⟨128, 8388617⟩ :=
  Derives.checkedStep (pivot := ⟨6, by decide⟩) step58 step11
    (by decide) (by decide) (by decide) (by decide)

private theorem step110 : Derives vars formula 4 ⟨8, 8388737⟩ :=
  Derives.checkedStep (pivot := ⟨6, by decide⟩) step8 step59
    (by decide) (by decide) (by decide) (by decide)

private theorem step111 : Derives vars formula 4 ⟨1, 8388744⟩ :=
  Derives.checkedStep (pivot := ⟨6, by decide⟩) step9 step59
    (by decide) (by decide) (by decide) (by decide)

private theorem step112 : Derives vars formula 4 ⟨8388608, 2686976⟩ :=
  Derives.checkedStep (pivot := ⟨22, by decide⟩) step60 step55
    (by decide) (by decide) (by decide) (by decide)

private theorem step113 : Derives vars formula 4 ⟨8978432, 2097152⟩ :=
  Derives.checkedStep (pivot := ⟨22, by decide⟩) step53 step61
    (by decide) (by decide) (by decide) (by decide)

private theorem step114 : Derives vars formula 4 ⟨2686976, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨22, by decide⟩) step62 step54
    (by decide) (by decide) (by decide) (by decide)

private theorem step115 : Derives vars formula 4 ⟨2097152, 8978432⟩ :=
  Derives.checkedStep (pivot := ⟨22, by decide⟩) step52 step63
    (by decide) (by decide) (by decide) (by decide)

private theorem step116 : Derives vars formula 4 ⟨11264, 4⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step72 step28
    (by decide) (by decide) (by decide) (by decide)

private theorem step117 : Derives vars formula 4 ⟨9220, 2048⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step29 step73
    (by decide) (by decide) (by decide) (by decide)

private theorem step118 : Derives vars formula 4 ⟨10244, 1024⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step74 step28
    (by decide) (by decide) (by decide) (by decide)

private theorem step119 : Derives vars formula 4 ⟨8192, 3076⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step29 step75
    (by decide) (by decide) (by decide) (by decide)

private theorem step120 : Derives vars formula 4 ⟨1028, 10240⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step76 step31
    (by decide) (by decide) (by decide) (by decide)

private theorem step121 : Derives vars formula 4 ⟨3072, 8196⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step30 step77
    (by decide) (by decide) (by decide) (by decide)

private theorem step122 : Derives vars formula 4 ⟨0, 11268⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step78 step31
    (by decide) (by decide) (by decide) (by decide)

private theorem step123 : Derives vars formula 4 ⟨2052, 9216⟩ :=
  Derives.checkedStep (pivot := ⟨9, by decide⟩) step30 step79
    (by decide) (by decide) (by decide) (by decide)

private theorem step124 : Derives vars formula 4 ⟨1376256, 524288⟩ :=
  Derives.checkedStep (pivot := ⟨14, by decide⟩) step83 step88
    (by decide) (by decide) (by decide) (by decide)

private theorem step125 : Derives vars formula 4 ⟨1835008, 65536⟩ :=
  Derives.checkedStep (pivot := ⟨14, by decide⟩) step89 step80
    (by decide) (by decide) (by decide) (by decide)

private theorem step126 : Derives vars formula 4 ⟨1114112, 786432⟩ :=
  Derives.checkedStep (pivot := ⟨14, by decide⟩) step90 step81
    (by decide) (by decide) (by decide) (by decide)

private theorem step127 : Derives vars formula 4 ⟨1572864, 327680⟩ :=
  Derives.checkedStep (pivot := ⟨14, by decide⟩) step82 step91
    (by decide) (by decide) (by decide) (by decide)

private theorem step128 : Derives vars formula 4 ⟨327680, 1572864⟩ :=
  Derives.checkedStep (pivot := ⟨14, by decide⟩) step92 step87
    (by decide) (by decide) (by decide) (by decide)

private theorem step129 : Derives vars formula 4 ⟨786432, 1114112⟩ :=
  Derives.checkedStep (pivot := ⟨14, by decide⟩) step84 step93
    (by decide) (by decide) (by decide) (by decide)

private theorem step130 : Derives vars formula 4 ⟨65536, 1835008⟩ :=
  Derives.checkedStep (pivot := ⟨14, by decide⟩) step85 step94
    (by decide) (by decide) (by decide) (by decide)

private theorem step131 : Derives vars formula 4 ⟨524288, 1376256⟩ :=
  Derives.checkedStep (pivot := ⟨14, by decide⟩) step95 step86
    (by decide) (by decide) (by decide) (by decide)

private theorem step132 : Derives vars formula 4 ⟨1028, 2048⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step117 step120
    (by decide) (by decide) (by decide) (by decide)

private theorem step133 : Derives vars formula 4 ⟨3072, 4⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step116 step121
    (by decide) (by decide) (by decide) (by decide)

private theorem step134 : Derives vars formula 4 ⟨0, 3076⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step119 step122
    (by decide) (by decide) (by decide) (by decide)

private theorem step135 : Derives vars formula 4 ⟨2052, 1024⟩ :=
  Derives.checkedStep (pivot := ⟨13, by decide⟩) step118 step123
    (by decide) (by decide) (by decide) (by decide)

private theorem step136 : Derives vars formula 4 ⟨1114112, 524288⟩ :=
  Derives.checkedStep (pivot := ⟨18, by decide⟩) step124 step126
    (by decide) (by decide) (by decide) (by decide)

private theorem step137 : Derives vars formula 4 ⟨1572864, 65536⟩ :=
  Derives.checkedStep (pivot := ⟨18, by decide⟩) step125 step127
    (by decide) (by decide) (by decide) (by decide)

private theorem step138 : Derives vars formula 4 ⟨65536, 1572864⟩ :=
  Derives.checkedStep (pivot := ⟨18, by decide⟩) step128 step130
    (by decide) (by decide) (by decide) (by decide)

private theorem step139 : Derives vars formula 4 ⟨524288, 1114112⟩ :=
  Derives.checkedStep (pivot := ⟨18, by decide⟩) step129 step131
    (by decide) (by decide) (by decide) (by decide)

private theorem step140 : Derives vars formula 4 ⟨2098180, 32⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step96 step132
    (by decide) (by decide) (by decide) (by decide)

private theorem step141 : Derives vars formula 4 ⟨1060, 2097152⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step100 step132
    (by decide) (by decide) (by decide) (by decide)

private theorem step142 : Derives vars formula 4 ⟨2099232, 4⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step133 step98
    (by decide) (by decide) (by decide) (by decide)

private theorem step143 : Derives vars formula 4 ⟨2048, 2097188⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step133 step102
    (by decide) (by decide) (by decide) (by decide)

private theorem step144 : Derives vars formula 4 ⟨2097184, 2052⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step99 step134
    (by decide) (by decide) (by decide) (by decide)

private theorem step145 : Derives vars formula 4 ⟨0, 2099236⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step103 step134
    (by decide) (by decide) (by decide) (by decide)

private theorem step146 : Derives vars formula 4 ⟨2097156, 1056⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step135 step97
    (by decide) (by decide) (by decide) (by decide)

private theorem step147 : Derives vars formula 4 ⟨36, 2098176⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step135 step101
    (by decide) (by decide) (by decide) (by decide)

private theorem step148 : Derives vars formula 4 ⟨9502720, 2097152⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step113 step136
    (by decide) (by decide) (by decide) (by decide)

private theorem step149 : Derives vars formula 4 ⟨3211264, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step114 step136
    (by decide) (by decide) (by decide) (by decide)

private theorem step150 : Derives vars formula 4 ⟨9437184, 2162688⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step137 step112
    (by decide) (by decide) (by decide) (by decide)

private theorem step151 : Derives vars formula 4 ⟨3145728, 8454144⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step137 step115
    (by decide) (by decide) (by decide) (by decide)

private theorem step152 : Derives vars formula 4 ⟨8454144, 3145728⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step113 step138
    (by decide) (by decide) (by decide) (by decide)

private theorem step153 : Derives vars formula 4 ⟨2162688, 9437184⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step114 step138
    (by decide) (by decide) (by decide) (by decide)

private theorem step154 : Derives vars formula 4 ⟨8388608, 3211264⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step139 step112
    (by decide) (by decide) (by decide) (by decide)

private theorem step155 : Derives vars formula 4 ⟨2097152, 9502720⟩ :=
  Derives.checkedStep (pivot := ⟨19, by decide⟩) step139 step115
    (by decide) (by decide) (by decide) (by decide)

private theorem step156 : Derives vars formula 4 ⟨2097184, 4⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step142 step144
    (by decide) (by decide) (by decide) (by decide)

private theorem step157 : Derives vars formula 4 ⟨0, 2097188⟩ :=
  Derives.checkedStep (pivot := ⟨11, by decide⟩) step143 step145
    (by decide) (by decide) (by decide) (by decide)

private theorem step158 : Derives vars formula 4 ⟨2097156, 32⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step140 step146
    (by decide) (by decide) (by decide) (by decide)

private theorem step159 : Derives vars formula 4 ⟨36, 2097152⟩ :=
  Derives.checkedStep (pivot := ⟨10, by decide⟩) step141 step147
    (by decide) (by decide) (by decide) (by decide)

private theorem step160 : Derives vars formula 4 ⟨9437184, 2097152⟩ :=
  Derives.checkedStep (pivot := ⟨16, by decide⟩) step148 step150
    (by decide) (by decide) (by decide) (by decide)

private theorem step161 : Derives vars formula 4 ⟨3145728, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨16, by decide⟩) step149 step151
    (by decide) (by decide) (by decide) (by decide)

private theorem step162 : Derives vars formula 4 ⟨8388608, 3145728⟩ :=
  Derives.checkedStep (pivot := ⟨16, by decide⟩) step152 step154
    (by decide) (by decide) (by decide) (by decide)

private theorem step163 : Derives vars formula 4 ⟨2097152, 9437184⟩ :=
  Derives.checkedStep (pivot := ⟨16, by decide⟩) step153 step155
    (by decide) (by decide) (by decide) (by decide)

private theorem step164 : Derives vars formula 4 ⟨2097187, 0⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step0 step156
    (by decide) (by decide) (by decide) (by decide)

private theorem step165 : Derives vars formula 4 ⟨2097184, 3⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step1 step156
    (by decide) (by decide) (by decide) (by decide)

private theorem step166 : Derives vars formula 4 ⟨3, 2097184⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step0 step157
    (by decide) (by decide) (by decide) (by decide)

private theorem step167 : Derives vars formula 4 ⟨0, 2097187⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step1 step157
    (by decide) (by decide) (by decide) (by decide)

private theorem step168 : Derives vars formula 4 ⟨2097154, 33⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step158 step2
    (by decide) (by decide) (by decide) (by decide)

private theorem step169 : Derives vars formula 4 ⟨2097153, 34⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step158 step3
    (by decide) (by decide) (by decide) (by decide)

private theorem step170 : Derives vars formula 4 ⟨34, 2097153⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step159 step2
    (by decide) (by decide) (by decide) (by decide)

private theorem step171 : Derives vars formula 4 ⟨33, 2097154⟩ :=
  Derives.checkedStep (pivot := ⟨2, by decide⟩) step159 step3
    (by decide) (by decide) (by decide) (by decide)

private theorem step172 : Derives vars formula 4 ⟨8388608, 2097152⟩ :=
  Derives.checkedStep (pivot := ⟨20, by decide⟩) step160 step162
    (by decide) (by decide) (by decide) (by decide)

private theorem step173 : Derives vars formula 4 ⟨2097152, 8388608⟩ :=
  Derives.checkedStep (pivot := ⟨20, by decide⟩) step161 step163
    (by decide) (by decide) (by decide) (by decide)

private theorem step174 : Derives vars formula 4 ⟨137, 2097152⟩ :=
  Derives.checkedStep (pivot := ⟨23, by decide⟩) step172 step108
    (by decide) (by decide) (by decide) (by decide)

private theorem step175 : Derives vars formula 4 ⟨128, 2097161⟩ :=
  Derives.checkedStep (pivot := ⟨23, by decide⟩) step172 step109
    (by decide) (by decide) (by decide) (by decide)

private theorem step176 : Derives vars formula 4 ⟨8, 2097281⟩ :=
  Derives.checkedStep (pivot := ⟨23, by decide⟩) step172 step110
    (by decide) (by decide) (by decide) (by decide)

private theorem step177 : Derives vars formula 4 ⟨1, 2097288⟩ :=
  Derives.checkedStep (pivot := ⟨23, by decide⟩) step172 step111
    (by decide) (by decide) (by decide) (by decide)

private theorem step178 : Derives vars formula 4 ⟨2097288, 1⟩ :=
  Derives.checkedStep (pivot := ⟨23, by decide⟩) step104 step173
    (by decide) (by decide) (by decide) (by decide)

private theorem step179 : Derives vars formula 4 ⟨2097281, 8⟩ :=
  Derives.checkedStep (pivot := ⟨23, by decide⟩) step105 step173
    (by decide) (by decide) (by decide) (by decide)

private theorem step180 : Derives vars formula 4 ⟨2097161, 128⟩ :=
  Derives.checkedStep (pivot := ⟨23, by decide⟩) step106 step173
    (by decide) (by decide) (by decide) (by decide)

private theorem step181 : Derives vars formula 4 ⟨2097152, 137⟩ :=
  Derives.checkedStep (pivot := ⟨23, by decide⟩) step107 step173
    (by decide) (by decide) (by decide) (by decide)

private theorem step182 : Derives vars formula 4 ⟨18874368, 1⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step183 : Derives vars formula 4 ⟨16777217, 2097152⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step184 : Derives vars formula 4 ⟨2097153, 16777216⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step185 : Derives vars formula 4 ⟨0, 18874369⟩ :=
  Derives.initial (by decide) (by decide) (by decide) (by decide)

private theorem step186 : Derives vars formula 4 ⟨18874402, 0⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step164 step182
    (by decide) (by decide) (by decide) (by decide)

private theorem step187 : Derives vars formula 4 ⟨18874368, 34⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step169 step182
    (by decide) (by decide) (by decide) (by decide)

private theorem step188 : Derives vars formula 4 ⟨18874496, 8⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step179 step182
    (by decide) (by decide) (by decide) (by decide)

private theorem step189 : Derives vars formula 4 ⟨18874376, 128⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step180 step182
    (by decide) (by decide) (by decide) (by decide)

private theorem step190 : Derives vars formula 4 ⟨16777216, 2097186⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step183 step167
    (by decide) (by decide) (by decide) (by decide)

private theorem step191 : Derives vars formula 4 ⟨16777250, 2097152⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step183 step170
    (by decide) (by decide) (by decide) (by decide)

private theorem step192 : Derives vars formula 4 ⟨16777344, 2097160⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step183 step175
    (by decide) (by decide) (by decide) (by decide)

private theorem step193 : Derives vars formula 4 ⟨16777224, 2097280⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step183 step176
    (by decide) (by decide) (by decide) (by decide)

private theorem step194 : Derives vars formula 4 ⟨2097184, 16777218⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step184 step165
    (by decide) (by decide) (by decide) (by decide)

private theorem step195 : Derives vars formula 4 ⟨2097154, 16777248⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step184 step168
    (by decide) (by decide) (by decide) (by decide)

private theorem step196 : Derives vars formula 4 ⟨2097288, 16777216⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step184 step178
    (by decide) (by decide) (by decide) (by decide)

private theorem step197 : Derives vars formula 4 ⟨2097152, 16777352⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step184 step181
    (by decide) (by decide) (by decide) (by decide)

private theorem step198 : Derives vars formula 4 ⟨2, 18874400⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step166 step185
    (by decide) (by decide) (by decide) (by decide)

private theorem step199 : Derives vars formula 4 ⟨32, 18874370⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step171 step185
    (by decide) (by decide) (by decide) (by decide)

private theorem step200 : Derives vars formula 4 ⟨136, 18874368⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step174 step185
    (by decide) (by decide) (by decide) (by decide)

private theorem step201 : Derives vars formula 4 ⟨0, 18874504⟩ :=
  Derives.checkedStep (pivot := ⟨0, by decide⟩) step177 step185
    (by decide) (by decide) (by decide) (by decide)

private theorem step202 : Derives vars formula 4 ⟨16777216, 34⟩ :=
  Derives.checkedStep (pivot := ⟨21, by decide⟩) step187 step190
    (by decide) (by decide) (by decide) (by decide)

private theorem step203 : Derives vars formula 4 ⟨16777250, 0⟩ :=
  Derives.checkedStep (pivot := ⟨21, by decide⟩) step186 step191
    (by decide) (by decide) (by decide) (by decide)

private theorem step204 : Derives vars formula 4 ⟨16777344, 8⟩ :=
  Derives.checkedStep (pivot := ⟨21, by decide⟩) step188 step192
    (by decide) (by decide) (by decide) (by decide)

private theorem step205 : Derives vars formula 4 ⟨16777224, 128⟩ :=
  Derives.checkedStep (pivot := ⟨21, by decide⟩) step189 step193
    (by decide) (by decide) (by decide) (by decide)

private theorem step206 : Derives vars formula 4 ⟨2, 16777248⟩ :=
  Derives.checkedStep (pivot := ⟨21, by decide⟩) step195 step198
    (by decide) (by decide) (by decide) (by decide)

private theorem step207 : Derives vars formula 4 ⟨32, 16777218⟩ :=
  Derives.checkedStep (pivot := ⟨21, by decide⟩) step194 step199
    (by decide) (by decide) (by decide) (by decide)

private theorem step208 : Derives vars formula 4 ⟨136, 16777216⟩ :=
  Derives.checkedStep (pivot := ⟨21, by decide⟩) step196 step200
    (by decide) (by decide) (by decide) (by decide)

private theorem step209 : Derives vars formula 4 ⟨0, 16777352⟩ :=
  Derives.checkedStep (pivot := ⟨21, by decide⟩) step197 step201
    (by decide) (by decide) (by decide) (by decide)

private theorem step210 : Derives vars formula 4 ⟨16777352, 32⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step67 step202
    (by decide) (by decide) (by decide) (by decide)

private theorem step211 : Derives vars formula 4 ⟨16777216, 168⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step69 step202
    (by decide) (by decide) (by decide) (by decide)

private theorem step212 : Derives vars formula 4 ⟨16777384, 0⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step203 step64
    (by decide) (by decide) (by decide) (by decide)

private theorem step213 : Derives vars formula 4 ⟨16777248, 136⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step203 step70
    (by decide) (by decide) (by decide) (by decide)

private theorem step214 : Derives vars formula 4 ⟨130, 16777224⟩ :=
  Derives.checkedStep (pivot := ⟨5, by decide⟩) step66 step206
    (by decide) (by decide) (by decide) (by decide)

private theorem step215 : Derives vars formula 4 ⟨10, 16777344⟩ :=
  Derives.checkedStep (pivot := ⟨5, by decide⟩) step68 step206
    (by decide) (by decide) (by decide) (by decide)

private theorem step216 : Derives vars formula 4 ⟨128, 16777226⟩ :=
  Derives.checkedStep (pivot := ⟨5, by decide⟩) step207 step65
    (by decide) (by decide) (by decide) (by decide)

private theorem step217 : Derives vars formula 4 ⟨8, 16777346⟩ :=
  Derives.checkedStep (pivot := ⟨5, by decide⟩) step207 step71
    (by decide) (by decide) (by decide) (by decide)

private theorem step218 : Derives vars formula 4 ⟨16777344, 32⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step210 step204
    (by decide) (by decide) (by decide) (by decide)

private theorem step219 : Derives vars formula 4 ⟨16777376, 0⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step212 step204
    (by decide) (by decide) (by decide) (by decide)

private theorem step220 : Derives vars formula 4 ⟨16777216, 136⟩ :=
  Derives.checkedStep (pivot := ⟨5, by decide⟩) step213 step211
    (by decide) (by decide) (by decide) (by decide)

private theorem step221 : Derives vars formula 4 ⟨2, 16777344⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step215 step209
    (by decide) (by decide) (by decide) (by decide)

private theorem step222 : Derives vars formula 4 ⟨128, 16777224⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step214 step216
    (by decide) (by decide) (by decide) (by decide)

private theorem step223 : Derives vars formula 4 ⟨0, 16777346⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step217 step209
    (by decide) (by decide) (by decide) (by decide)

private theorem step224 : Derives vars formula 4 ⟨16777344, 0⟩ :=
  Derives.checkedStep (pivot := ⟨5, by decide⟩) step219 step218
    (by decide) (by decide) (by decide) (by decide)

private theorem step225 : Derives vars formula 4 ⟨16777216, 128⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step205 step220
    (by decide) (by decide) (by decide) (by decide)

private theorem step226 : Derives vars formula 4 ⟨128, 16777216⟩ :=
  Derives.checkedStep (pivot := ⟨3, by decide⟩) step208 step222
    (by decide) (by decide) (by decide) (by decide)

private theorem step227 : Derives vars formula 4 ⟨0, 16777344⟩ :=
  Derives.checkedStep (pivot := ⟨1, by decide⟩) step221 step223
    (by decide) (by decide) (by decide) (by decide)

private theorem step228 : Derives vars formula 4 ⟨16777216, 0⟩ :=
  Derives.checkedStep (pivot := ⟨7, by decide⟩) step224 step225
    (by decide) (by decide) (by decide) (by decide)

private theorem step229 : Derives vars formula 4 ⟨0, 16777216⟩ :=
  Derives.checkedStep (pivot := ⟨7, by decide⟩) step226 step227
    (by decide) (by decide) (by decide) (by decide)

private theorem step230 : Derives vars formula 4 ⟨0, 0⟩ :=
  Derives.checkedStep (pivot := ⟨24, by decide⟩) step228 step229
    (by decide) (by decide) (by decide) (by decide)

theorem chosenEdges :
    edges[0]? = some (0, 2) ∧ edges[21]? = some (12, 13) := by decide

theorem noCrossEdge :
    [undirected 0 12, undirected 0 13, undirected 2 12, undirected 2 13].all
      (fun e => !edges.contains e) = true := by decide

theorem containsTriangle :
    [(4, 6), (4, 7), (6, 7)].all (fun e => edges.contains e) = true := by decide

theorem heldOutWidthFour : Derives vars formula 4 emptyClause := step230

#print axioms heldOutWidthFour

end Battle006NoCross
