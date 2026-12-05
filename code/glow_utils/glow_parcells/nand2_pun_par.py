########################################################################
#
# Copyright 2026 Dr. Dušan Grujić (dusan.grujic@etf.bg.ac.rs)
# 
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
# 
#    https://www.apache.org/licenses/LICENSE-2.0
# 
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
########################################################################

# Parametrized NAND2 pull-up network subcircuit
# Terminals:
#   A       input
#   B       input
#   Y       output
#   VDD     power supply
# Parameters:
#   WP      total width of PMOS transistor channel, default 450 nm
#   L       channel length, default 130 nm
#   NGP     number of PMOS transistor gates, default 1

from glow_utils.symsubcircuit import Symsubcircuit
from glow_utils.symmosfet import SymPMOS

def gen_nand2_pun_par():
    global nand2_pun_par
    nand2_pun_par = Symsubcircuit("nand2_pun_par", ['A', 'B', 'Y', 'VDD', 'VSS'], {'WP' : 450e-9, 'L' : 130e-9, 'NGP' : 1})
    p0 = SymPMOS("P0", ['Y', 'A', 'VDD', 'VDD'], {'w' : 'ppar("WP")', 'l' : 'ppar("L")', 'ng' : 'ppar("NGP")'})
    p1 = SymPMOS("P1", ['Y', 'B', 'VDD', 'VDD'], {'w' : 'ppar("WP")', 'l' : 'ppar("L")', 'ng' : 'ppar("NGP")'})
    nand2_pun_par.addElement([p0, p1])

gen_nand2_pun_par()
