# NAND4N2

Four input NAND gate with two inputs inverted

## Pin information

| Pin   | Description   |
| :-:    | :-            |
| AN | Input AN, inverted |
| BN | Input BN, inverted |
| C | Input C |
| D | Input D |
| Y | Output |
| VDD | Power supply |
| VSS | Ground |


## Logic function and Truth table

### Logic function (Python)
<div align="center">
Y = ~(~AN & ~BN & C & D)
</div>

### Logic function (Boolean)
\\[ Y = \overline{\overline{AN} \cdot \overline{BN} \cdot C \cdot D} \\]

### Truth Table for Y


| AN | BN | C | D | Y |
| :--- | :--- | :--- | :--- | :--- |
| 1 | - | - | - | 1 | 
| - | 1 | - | - | 1 | 
| - | - | 0 | - | 1 | 
| - | - | - | 0 | 1 | 
| 0 | 0 | 1 | 1 | 0 | 


## Symbol

<div align="center">
<img src="figs/NAND4N2_sym.svg" />
</div>

## Schematic

<div align="center">
<img src="figs/NAND4N2_sch.svg" />
</div>

## Cell variants

| Cell name <br> | Width <br> [unit sites] | Area <br> [\\(\mu m^2\\)] |
| :-        | :-:   | :-:   |
| [NAND4N2_DL](#nand4n2_dl) | 8 | 16.5888 |
| [NAND4N2_D1](#nand4n2_d1) | 8 | 16.5888 |
| [NAND4N2_D2](#nand4n2_d2) | 11 | 22.8096 |



### NAND4N2_DL

#### Hierarchical SPICE netlist
```spice
.subckt NAND4N2_DL AN BN C D Y VDD VSS
Xnand4 A B C D Y VDD VSS nand4_par WN=3.8e-07 WP=3e-07 
Xinv1 AN A VDD VSS inv_par WN=1.5e-07 WP=2.3e-07 
Xinv2 BN B VDD VSS inv_par WN=1.5e-07 WP=2.3e-07 
.ends
```

#### Flat SPICE netlist
```spice
.subckt NAND4N2_DL AN BN C D Y VDD VSS
XMN0 n0 D VSS VSS sg13_lv_nmos w=3.8e-07 l=1.3e-07 ad=1.178e-13 as=1.178e-13 pd=1.38e-06 ps=1.38e-06 ng=1 
XMN1 n1 C n0 VSS sg13_lv_nmos w=3.8e-07 l=1.3e-07 ad=1.178e-13 as=1.178e-13 pd=1.38e-06 ps=1.38e-06 ng=1 
XMN2 n2 n3 n1 VSS sg13_lv_nmos w=3.8e-07 l=1.3e-07 ad=1.178e-13 as=1.178e-13 pd=1.38e-06 ps=1.38e-06 ng=1 
XMN3 Y n4 n2 VSS sg13_lv_nmos w=3.8e-07 l=1.3e-07 ad=1.178e-13 as=1.178e-13 pd=1.38e-06 ps=1.38e-06 ng=1 
XMP0 Y n4 VDD VDD sg13_lv_pmos w=3e-07 l=1.3e-07 ad=9.3e-14 as=9.3e-14 pd=1.22e-06 ps=1.22e-06 ng=1 
XMP1 Y n3 VDD VDD sg13_lv_pmos w=3e-07 l=1.3e-07 ad=9.3e-14 as=9.3e-14 pd=1.22e-06 ps=1.22e-06 ng=1 
XMP2 Y C VDD VDD sg13_lv_pmos w=3e-07 l=1.3e-07 ad=9.3e-14 as=9.3e-14 pd=1.22e-06 ps=1.22e-06 ng=1 
XMP3 Y D VDD VDD sg13_lv_pmos w=3e-07 l=1.3e-07 ad=9.3e-14 as=9.3e-14 pd=1.22e-06 ps=1.22e-06 ng=1 
XMN4 n4 AN VSS VSS sg13_lv_nmos w=1.5e-07 l=1.3e-07 ad=4.65e-14 as=4.65e-14 pd=9.2e-07 ps=9.2e-07 ng=1 
XMP4 n4 AN VDD VDD sg13_lv_pmos w=2.3e-07 l=1.3e-07 ad=7.13e-14 as=7.13e-14 pd=1.08e-06 ps=1.08e-06 ng=1 
XMN5 n3 BN VSS VSS sg13_lv_nmos w=1.5e-07 l=1.3e-07 ad=4.65e-14 as=4.65e-14 pd=9.2e-07 ps=9.2e-07 ng=1 
XMP5 n3 BN VDD VDD sg13_lv_pmos w=2.3e-07 l=1.3e-07 ad=7.13e-14 as=7.13e-14 pd=1.08e-06 ps=1.08e-06 ng=1 
.ends
```

#### CDL netlist
```cdl
.SUBCKT NAND4N2_DL AN BN C D Y VDD VSS
*.PININFO AN:I BN:I C:I D:I Y:O VDD:B VSS:B 
MN0 n0 D VSS VSS sg13_lv_nmos w=3.8e-07 l=1.3e-07 ng=1 
MN1 n1 C n0 VSS sg13_lv_nmos w=3.8e-07 l=1.3e-07 ng=1 
MN2 n2 n3 n1 VSS sg13_lv_nmos w=3.8e-07 l=1.3e-07 ng=1 
MN3 Y n4 n2 VSS sg13_lv_nmos w=3.8e-07 l=1.3e-07 ng=1 
MP0 Y n4 VDD VDD sg13_lv_pmos w=3e-07 l=1.3e-07 ng=1 
MP1 Y n3 VDD VDD sg13_lv_pmos w=3e-07 l=1.3e-07 ng=1 
MP2 Y C VDD VDD sg13_lv_pmos w=3e-07 l=1.3e-07 ng=1 
MP3 Y D VDD VDD sg13_lv_pmos w=3e-07 l=1.3e-07 ng=1 
MN4 n4 AN VSS VSS sg13_lv_nmos w=1.5e-07 l=1.3e-07 ng=1 
MP4 n4 AN VDD VDD sg13_lv_pmos w=2.3e-07 l=1.3e-07 ng=1 
MN5 n3 BN VSS VSS sg13_lv_nmos w=1.5e-07 l=1.3e-07 ng=1 
MP5 n3 BN VDD VDD sg13_lv_pmos w=2.3e-07 l=1.3e-07 ng=1 
.ENDS
```

#### Layout

<div align="center">
<img src="figs/NAND4N2_DL.svg" height=500/>
</div>

### NAND4N2_D1

#### Hierarchical SPICE netlist
```spice
.subckt NAND4N2_D1 AN BN C D Y VDD VSS
Xnand4 A B C D Y VDD VSS NAND4_D1 
Xinv1 AN A VDD VSS inv_par WN=2e-07 WP=3e-07 
Xinv2 BN B VDD VSS inv_par WN=2e-07 WP=3e-07 
.ends
```

#### Flat SPICE netlist
```spice
.subckt NAND4N2_D1 AN BN C D Y VDD VSS
XMN0 n0 D VSS VSS sg13_lv_nmos w=8e-07 l=1.3e-07 ad=2.48e-13 as=2.48e-13 pd=2.22e-06 ps=2.22e-06 ng=1 
XMN1 n1 C n0 VSS sg13_lv_nmos w=8e-07 l=1.3e-07 ad=2.48e-13 as=2.48e-13 pd=2.22e-06 ps=2.22e-06 ng=1 
XMN2 n2 n3 n1 VSS sg13_lv_nmos w=8e-07 l=1.3e-07 ad=2.48e-13 as=2.48e-13 pd=2.22e-06 ps=2.22e-06 ng=1 
XMN3 Y n4 n2 VSS sg13_lv_nmos w=8e-07 l=1.3e-07 ad=2.48e-13 as=2.48e-13 pd=2.22e-06 ps=2.22e-06 ng=1 
XMP0 Y n4 VDD VDD sg13_lv_pmos w=7e-07 l=1.3e-07 ad=2.17e-13 as=2.17e-13 pd=2.02e-06 ps=2.02e-06 ng=1 
XMP1 Y n3 VDD VDD sg13_lv_pmos w=7e-07 l=1.3e-07 ad=2.17e-13 as=2.17e-13 pd=2.02e-06 ps=2.02e-06 ng=1 
XMP2 Y C VDD VDD sg13_lv_pmos w=7e-07 l=1.3e-07 ad=2.17e-13 as=2.17e-13 pd=2.02e-06 ps=2.02e-06 ng=1 
XMP3 Y D VDD VDD sg13_lv_pmos w=7e-07 l=1.3e-07 ad=2.17e-13 as=2.17e-13 pd=2.02e-06 ps=2.02e-06 ng=1 
XMN4 n4 AN VSS VSS sg13_lv_nmos w=2e-07 l=1.3e-07 ad=6.2e-14 as=6.2e-14 pd=1.02e-06 ps=1.02e-06 ng=1 
XMP4 n4 AN VDD VDD sg13_lv_pmos w=3e-07 l=1.3e-07 ad=9.3e-14 as=9.3e-14 pd=1.22e-06 ps=1.22e-06 ng=1 
XMN5 n3 BN VSS VSS sg13_lv_nmos w=2e-07 l=1.3e-07 ad=6.2e-14 as=6.2e-14 pd=1.02e-06 ps=1.02e-06 ng=1 
XMP5 n3 BN VDD VDD sg13_lv_pmos w=3e-07 l=1.3e-07 ad=9.3e-14 as=9.3e-14 pd=1.22e-06 ps=1.22e-06 ng=1 
.ends
```

#### CDL netlist
```cdl
.SUBCKT NAND4N2_D1 AN BN C D Y VDD VSS
*.PININFO AN:I BN:I C:I D:I Y:O VDD:B VSS:B 
MN0 n0 D VSS VSS sg13_lv_nmos w=8e-07 l=1.3e-07 ng=1 
MN1 n1 C n0 VSS sg13_lv_nmos w=8e-07 l=1.3e-07 ng=1 
MN2 n2 n3 n1 VSS sg13_lv_nmos w=8e-07 l=1.3e-07 ng=1 
MN3 Y n4 n2 VSS sg13_lv_nmos w=8e-07 l=1.3e-07 ng=1 
MP0 Y n4 VDD VDD sg13_lv_pmos w=7e-07 l=1.3e-07 ng=1 
MP1 Y n3 VDD VDD sg13_lv_pmos w=7e-07 l=1.3e-07 ng=1 
MP2 Y C VDD VDD sg13_lv_pmos w=7e-07 l=1.3e-07 ng=1 
MP3 Y D VDD VDD sg13_lv_pmos w=7e-07 l=1.3e-07 ng=1 
MN4 n4 AN VSS VSS sg13_lv_nmos w=2e-07 l=1.3e-07 ng=1 
MP4 n4 AN VDD VDD sg13_lv_pmos w=3e-07 l=1.3e-07 ng=1 
MN5 n3 BN VSS VSS sg13_lv_nmos w=2e-07 l=1.3e-07 ng=1 
MP5 n3 BN VDD VDD sg13_lv_pmos w=3e-07 l=1.3e-07 ng=1 
.ENDS
```

#### Layout

<div align="center">
<img src="figs/NAND4N2_D1.svg" height=500/>
</div>

### NAND4N2_D2

#### Hierarchical SPICE netlist
```spice
.subckt NAND4N2_D2 AN BN C D Y VDD VSS
Xpdn1 C D NX VSS VSS nand2_pdn_float_par WN=7e-07 WP=1.2e-06 NGN=1 NGP=1 
Xpdn2 C D NX VSS VSS nand2_pdn_float_par WN=7e-07 WP=1.2e-06 NGN=1 NGP=1 
Xpdn3 A B Y NX VSS nand2_pdn_float_par WN=7e-07 WP=1.2e-06 NGN=1 NGP=1 
Xpdn4 A B Y NX VSS nand2_pdn_float_par WN=7e-07 WP=1.2e-06 NGN=1 NGP=1 
Xpun1 A B Y VDD VSS nand2_pun_par WN=7e-07 WP=1.2e-06 NGN=1 NGP=1 
Xpun2 C D Y VDD VSS nand2_pun_par WN=7e-07 WP=1.2e-06 NGN=1 NGP=1 
Xinv1 AN A VDD VSS inv_par WN=4e-07 WP=6e-07 
Xinv2 BN B VDD VSS inv_par WN=4e-07 WP=6e-07 
.ends
```

#### Flat SPICE netlist
```spice
.subckt NAND4N2_D2 AN BN C D Y VDD VSS
XMN0 n0 D VSS VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ad=2.17e-13 as=2.17e-13 pd=2.02e-06 ps=2.02e-06 ng=1 
XMN1 n1 C n0 VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ad=2.17e-13 as=2.17e-13 pd=2.02e-06 ps=2.02e-06 ng=1 
XMN2 n2 D VSS VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ad=2.17e-13 as=2.17e-13 pd=2.02e-06 ps=2.02e-06 ng=1 
XMN3 n1 C n2 VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ad=2.17e-13 as=2.17e-13 pd=2.02e-06 ps=2.02e-06 ng=1 
XMN4 n3 n4 n1 VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ad=2.17e-13 as=2.17e-13 pd=2.02e-06 ps=2.02e-06 ng=1 
XMN5 Y n5 n3 VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ad=2.17e-13 as=2.17e-13 pd=2.02e-06 ps=2.02e-06 ng=1 
XMN6 n6 n4 n1 VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ad=2.17e-13 as=2.17e-13 pd=2.02e-06 ps=2.02e-06 ng=1 
XMN7 Y n5 n6 VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ad=2.17e-13 as=2.17e-13 pd=2.02e-06 ps=2.02e-06 ng=1 
XMP0 Y n5 VDD VDD sg13_lv_pmos w=1.2e-06 l=1.3e-07 ad=3.72e-13 as=3.72e-13 pd=3.02e-06 ps=3.02e-06 ng=1 
XMP1 Y n4 VDD VDD sg13_lv_pmos w=1.2e-06 l=1.3e-07 ad=3.72e-13 as=3.72e-13 pd=3.02e-06 ps=3.02e-06 ng=1 
XMP2 Y C VDD VDD sg13_lv_pmos w=1.2e-06 l=1.3e-07 ad=3.72e-13 as=3.72e-13 pd=3.02e-06 ps=3.02e-06 ng=1 
XMP3 Y D VDD VDD sg13_lv_pmos w=1.2e-06 l=1.3e-07 ad=3.72e-13 as=3.72e-13 pd=3.02e-06 ps=3.02e-06 ng=1 
XMN8 n5 AN VSS VSS sg13_lv_nmos w=4e-07 l=1.3e-07 ad=1.24e-13 as=1.24e-13 pd=1.42e-06 ps=1.42e-06 ng=1 
XMP4 n5 AN VDD VDD sg13_lv_pmos w=6e-07 l=1.3e-07 ad=1.86e-13 as=1.86e-13 pd=1.82e-06 ps=1.82e-06 ng=1 
XMN9 n4 BN VSS VSS sg13_lv_nmos w=4e-07 l=1.3e-07 ad=1.24e-13 as=1.24e-13 pd=1.42e-06 ps=1.42e-06 ng=1 
XMP5 n4 BN VDD VDD sg13_lv_pmos w=6e-07 l=1.3e-07 ad=1.86e-13 as=1.86e-13 pd=1.82e-06 ps=1.82e-06 ng=1 
.ends
```

#### CDL netlist
```cdl
.SUBCKT NAND4N2_D2 AN BN C D Y VDD VSS
*.PININFO AN:I BN:I C:I D:I Y:O VDD:B VSS:B 
MN0 n0 D VSS VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ng=1 
MN1 n1 C n0 VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ng=1 
MN2 n2 D VSS VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ng=1 
MN3 n1 C n2 VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ng=1 
MN4 n3 n4 n1 VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ng=1 
MN5 Y n5 n3 VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ng=1 
MN6 n6 n4 n1 VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ng=1 
MN7 Y n5 n6 VSS sg13_lv_nmos w=7e-07 l=1.3e-07 ng=1 
MP0 Y n5 VDD VDD sg13_lv_pmos w=1.2e-06 l=1.3e-07 ng=1 
MP1 Y n4 VDD VDD sg13_lv_pmos w=1.2e-06 l=1.3e-07 ng=1 
MP2 Y C VDD VDD sg13_lv_pmos w=1.2e-06 l=1.3e-07 ng=1 
MP3 Y D VDD VDD sg13_lv_pmos w=1.2e-06 l=1.3e-07 ng=1 
MN8 n5 AN VSS VSS sg13_lv_nmos w=4e-07 l=1.3e-07 ng=1 
MP4 n5 AN VDD VDD sg13_lv_pmos w=6e-07 l=1.3e-07 ng=1 
MN9 n4 BN VSS VSS sg13_lv_nmos w=4e-07 l=1.3e-07 ng=1 
MP5 n4 BN VDD VDD sg13_lv_pmos w=6e-07 l=1.3e-07 ng=1 
.ENDS
```

#### Layout

<div align="center">
<img src="figs/NAND4N2_D2.svg" height=500/>
</div>

## Pin capacitance
No pin capacitance data


## Static power
No static power data


## Dynamic power
No dynamic power data


## Delay
No delay data

