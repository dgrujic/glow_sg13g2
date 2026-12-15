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
from sympy import Nor, Not
from sympy.abc import x, y, z, w

def info():
    """
    Returns a dictionary with cell information
    Key         Value
    name        Cell name
    pinList     List of cell pins
    description Cell description
    """
    cellInfo = { 'name' : 'NOR4N2_D2',
                 'pinList' : ['AN', 'BN', 'C', 'D', 'Y', 'VDD', 'VSS'],
                 'description' : 'NOR4 with inverted inputs A, B and drive strength x2'
    }
    return cellInfo

def generate(genFlat = True, anonimize = True):
    """
    Generate the circuit structure.
    If genFlat = True generate a flat circuit with suffix _flat
    If anonimize = True anonimize devices and nodes in the generated flat circuit
    """
    cellInfo = info()

    NOR4N2_D2 = Symsubcircuit(cellInfo['name'], cellInfo['pinList'])
    nor4_pins = nor4_par.getTerminals()
    wn = SymTech.technology['nor4x2WN']
    wp = SymTech.technology['nor4x2WP'] / 2
    ngp = 1
    ngn = 1
    nor4_pdn1 = nor2_pdn_par('nor_pdn1', ['A', 'B', 'Y', 'VSS', 'VSS'], {'WP' : wp, 'NGP' : ngp, 'WN' : wn, 'NGN' : ngn})
    nor4_pdn2 = nor2_pdn_par('nor_pdn2', ['C', 'D', 'Y', 'VSS', 'VSS'], {'WP' : wp, 'NGP' : ngp, 'WN' : wn, 'NGN' : ngn})
    nor4_pun1 = nor2_pun_float_par('nor_pun1', ['D', 'C', 'NX1', 'VDD', 'VDD'], {'WP' : wp, 'NGP' : ngp, 'WN' : wn, 'NGN' : ngn})
    nor4_pun2 = nor2_pun_float_par('nor_pun2', ['D', 'C', 'NX2', 'VDD', 'VDD'], {'WP' : wp, 'NGP' : ngp, 'WN' : wn, 'NGN' : ngn})
    nor4_pun3 = nor2_pun_float_par('nor_pun3', ['B', 'A', 'Y', 'NX1', 'VDD'], {'WP' : wp, 'NGP' : ngp, 'WN' : wn, 'NGN' : ngn})
    nor4_pun4 = nor2_pun_float_par('nor_pun4', ['B', 'A', 'Y', 'NX2', 'VDD'], {'WP' : wp, 'NGP' : ngp, 'WN' : wn, 'NGN' : ngn})

    inv_wn = 530e-9
    inv_wp = 800e-9
    inv_inst1 = inv_par('inv1', ['AN', 'A', 'VDD', 'VSS'], {'WN' : inv_wn, 'WP' : inv_wp})
    inv_inst2 = inv_par('inv2', ['BN', 'B', 'VDD', 'VSS'], {'WN' : inv_wn, 'WP' : inv_wp})
    NOR4N2_D2.addElement([inv_inst1, inv_inst2, nor4_pdn1, nor4_pdn2, nor4_pun1, nor4_pun2, nor4_pun3, nor4_pun4])

    # Flatten the circuit
    if genFlat:
        NOR4N2_D2_flat = NOR4N2_D2.flat()
    if anonimize:
        NOR4N2_D2_flat.anonimize()

def check(verbose = False):
    """
    Check if the circuit works as expected
    """
    expectedFns = [ Nor(Not(x), Not(y), z, w) ]
    cellInfo = info()
    name = cellInfo["name"]
    allCircuits = Symsubcircuit.getSubckts()
    circuit = allCircuits[ name + "_flat" ]
    sim = Symsim(circuit, verbose = verbose)
    return sim.combCheck(expectedFns)
