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
from sympy import Nand, Not
from sympy.abc import x, y, z, w

def info():
    """
    Returns a dictionary with cell information
    Key         Value
    name        Cell name
    pinList     List of cell pins
    description Cell description
    """
    cellInfo = { 'name' : 'NAND4N2_D2',
                 'pinList' : ['AN', 'BN', 'C', 'D', 'Y', 'VDD', 'VSS'],
                 'description' : 'NAND4 with inverted inputs A, B and drive strength x2'
    }
    return cellInfo

def generate(genFlat = True, anonimize = True):
    """
    Generate the circuit structure.
    If genFlat = True generate a flat circuit with suffix _flat
    If anonimize = True anonimize devices and nodes in the generated flat circuit
    """
    cellInfo = info()

    NAND4N2_D2 = Symsubcircuit(cellInfo['name'], cellInfo['pinList'])
    nand_name = "NAND4_D2"
    Symsubcircuit.importCell(nand_name)

    wp = 1200e-9
    wn = 700e-9
    ngn = 1
    ngp = 1

    pdn1 = nand2_pdn_float_par('pdn1', ['C', 'D', 'NX', 'VSS', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })
    pdn2 = nand2_pdn_float_par('pdn2', ['C', 'D', 'NX', 'VSS', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })
    pdn3 = nand2_pdn_float_par('pdn3', ['A', 'B', 'Y', 'NX', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })
    pdn4 = nand2_pdn_float_par('pdn4', ['A', 'B', 'Y', 'NX', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })

    pun1 = nand2_pun_par('pun1', ['A', 'B', 'Y', 'VDD', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })
    pun2 = nand2_pun_par('pun2', ['C', 'D', 'Y', 'VDD', 'VSS'], {'WN' : wn, 'WP' : wp, 'NGN' : ngn, 'NGP' : ngp })

    inv_wn = 400e-9
    inv_wp = 600e-9
    invA_inst = inv_par('inv1', ['AN', 'A', 'VDD', 'VSS'], {'WN' : inv_wn, 'WP' : inv_wp})
    invB_inst = inv_par('inv2', ['BN', 'B', 'VDD', 'VSS'], {'WN' : inv_wn, 'WP' : inv_wp})
    NAND4N2_D2.addElement([pdn1, pdn2, pdn3, pdn4, pun1, pun2, invA_inst, invB_inst])

    # Flatten the circuit
    if genFlat:
        NAND4N2_D2_flat = NAND4N2_D2.flat()
    if anonimize:
        NAND4N2_D2_flat.anonimize()

def check(verbose = False):
    """
    Check if the circuit works as expected
    """
    expectedFns = [ Nand(Not(x), Not(y), z, w) ]
    cellInfo = info()
    name = cellInfo["name"]
    allCircuits = Symsubcircuit.getSubckts()
    circuit = allCircuits[ name + "_flat" ]
    sim = Symsim(circuit, verbose = verbose)
    return sim.combCheck(expectedFns)

