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

from glow_parcells import *
from glow_utils.symsim import Symsim
from glow_utils.symtech import SymTech
from sympy import Nand
from sympy.abc import x, y, z, w

def info():
    """
    Returns a dictionary with cell information
    Key         Value
    name        Cell name
    pinList     List of cell pins
    description Cell description
    """
    cellInfo = { 'name' : 'NAND4_D4',
                 'pinList' : ['A', 'B', 'C', 'D', 'Y', 'VDD', 'VSS'],
                 'description' : 'NAND2 with drive strength x4'
    }
    return cellInfo

def generate(genFlat = True, anonimize = True):
    """
    Generate the circuit structure.
    If genFlat = True generate a flat circuit with suffix _flat
    If anonimize = True anonimize devices and nodes in the generated flat circuit
    """
    cellInfo = info()

    wn = 1060e-9
    ngn = 1
    wp = 2600e-9
    ngp = 2

    NAND4_D4 = Symsubcircuit(cellInfo['name'], cellInfo['pinList'])

    pdn1 = nand2_pdn_float_par('pdn1', ['C', 'D', 'NX', 'VSS', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })
    pdn2 = nand2_pdn_float_par('pdn2', ['C', 'D', 'NX', 'VSS', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })
    pdn3 = nand2_pdn_float_par('pdn3', ['A', 'B', 'Y', 'NX', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })
    pdn4 = nand2_pdn_float_par('pdn4', ['A', 'B', 'Y', 'NX', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })
    pdn5 = nand2_pdn_float_par('pdn5', ['C', 'D', 'NX', 'VSS', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })
    pdn6 = nand2_pdn_float_par('pdn6', ['A', 'B', 'Y', 'NX', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })    

    pun1 = nand2_pun_par('pun1', ['A', 'B', 'Y', 'VDD', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })
    pun2 = nand2_pun_par('pun2', ['C', 'D', 'Y', 'VDD', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })

    NAND4_D4.addElement([pdn1, pdn2, pdn3, pdn4, pdn5, pdn6, pun1, pun2])

    # Flatten the circuit
    if genFlat:
        NAND4_D4_flat = NAND4_D4.flat()
    if anonimize:
        NAND4_D4_flat.anonimize()

def check(verbose = False):
    """
    Check if the circuit works as expected
    """
    expectedFns = [ Nand(x, y, z, w) ]
    cellInfo = info()
    name = cellInfo["name"]
    allCircuits = Symsubcircuit.getSubckts()
    circuit = allCircuits[ name + "_flat" ]
    sim = Symsim(circuit, verbose = verbose)
    return sim.combCheck(expectedFns)

