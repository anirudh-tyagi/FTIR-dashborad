"""
FTIR Reference Database
Comprehensive mapping of functional groups to their characteristic wavenumbers
"""

FTIR_REFERENCE_DATABASE = {
    "O-H (Alcohols)": {
        "range": [3200, 3600],
        "description": "O-H stretch (broad)",
        "intensity": "strong",
        "compounds": ["alcohols", "phenols"]
    },
    "O-H (Carboxylic acids)": {
        "range": [2500, 3300],
        "description": "O-H stretch (very broad)",
        "intensity": "strong",
        "compounds": ["carboxylic acids"]
    },
    "N-H (Amines)": {
        "range": [3300, 3500],
        "description": "N-H stretch",
        "intensity": "medium",
        "compounds": ["primary amines", "secondary amines"]
    },
    "C-H (Alkanes)": {
        "range": [2850, 2960],
        "description": "C-H stretch",
        "intensity": "strong",
        "compounds": ["alkanes", "alkyl groups"]
    },
    "C-H (Aromatic)": {
        "range": [3000, 3100],
        "description": "Aromatic C-H stretch",
        "intensity": "medium",
        "compounds": ["aromatic compounds"]
    },
    "C≡N (Nitriles)": {
        "range": [2210, 2260],
        "description": "C≡N stretch",
        "intensity": "medium",
        "compounds": ["nitriles"]
    },
    "C=O (Carbonyl)": {
        "range": [1650, 1750],
        "description": "C=O stretch",
        "intensity": "strong",
        "compounds": ["ketones", "aldehydes", "esters", "carboxylic acids"]
    },
    "C=O (Ketones)": {
        "range": [1705, 1725],
        "description": "C=O stretch (ketones)",
        "intensity": "strong",
        "compounds": ["ketones"]
    },
    "C=O (Esters)": {
        "range": [1735, 1750],
        "description": "C=O stretch (esters)",
        "intensity": "strong",
        "compounds": ["esters"]
    },
    "C=O (Amides)": {
        "range": [1630, 1690],
        "description": "C=O stretch (amides)",
        "intensity": "strong",
        "compounds": ["amides", "peptides", "proteins"]
    },
    "C=C (Alkenes)": {
        "range": [1620, 1680],
        "description": "C=C stretch",
        "intensity": "variable",
        "compounds": ["alkenes"]
    },
    "C=C (Aromatic)": {
        "range": [1450, 1600],
        "description": "Aromatic C=C stretch",
        "intensity": "variable",
        "compounds": ["aromatic compounds"]
    },
    "N-H (Amides)": {
        "range": [1550, 1650],
        "description": "N-H bend (amide II)",
        "intensity": "medium",
        "compounds": ["amides"]
    },
    "C-O (Alcohols, Ethers, Esters)": {
        "range": [1000, 1300],
        "description": "C-O stretch",
        "intensity": "strong",
        "compounds": ["alcohols", "ethers", "esters"]
    },
    "C-N (Amines)": {
        "range": [1020, 1250],
        "description": "C-N stretch",
        "intensity": "medium",
        "compounds": ["amines"]
    },
    "S=O (Sulfones, Sulfonates)": {
        "range": [1300, 1350],
        "description": "S=O stretch",
        "intensity": "strong",
        "compounds": ["sulfones", "sulfonates"]
    },
    "P=O (Phosphates)": {
        "range": [1100, 1200],
        "description": "P=O stretch",
        "intensity": "strong",
        "compounds": ["phosphates"]
    },
    "C-Cl": {
        "range": [600, 800],
        "description": "C-Cl stretch",
        "intensity": "strong",
        "compounds": ["chlorinated compounds"]
    },
    "C-Br": {
        "range": [500, 600],
        "description": "C-Br stretch",
        "intensity": "strong",
        "compounds": ["brominated compounds"]
    },
    "Fingerprint Region": {
        "range": [400, 1500],
        "description": "Complex vibrations unique to molecule",
        "intensity": "variable",
        "compounds": ["all organic compounds"]
    }
}

# Polymer-specific reference spectra
POLYMER_SIGNATURES = {
    "PE (Polyethylene)": {
        "key_peaks": [2916, 2849, 1472, 719],
        "description": "Strong C-H stretching at 2916, 2849; CH2 bending at 1472; rocking at 719",
        "functional_groups": ["C-H (Alkanes)"]
    },
    "PP (Polypropylene)": {
        "key_peaks": [2950, 2916, 2838, 1456, 1375, 1167, 998, 973, 841],
        "description": "C-H stretching; CH3 bending at 1375; characteristic peaks at 1167, 998, 973",
        "functional_groups": ["C-H (Alkanes)"]
    },
    "PS (Polystyrene)": {
        "key_peaks": [3025, 2920, 1601, 1493, 1452, 756, 698],
        "description": "Aromatic C-H at 3025; aromatic C=C at 1601, 1493; monosubstituted benzene at 756, 698",
        "functional_groups": ["C-H (Aromatic)", "C=C (Aromatic)"]
    },
    "PVC (Polyvinyl chloride)": {
        "key_peaks": [2916, 1430, 1330, 1254, 960, 872, 690, 614],
        "description": "C-H stretching; C-Cl stretching at 690, 614",
        "functional_groups": ["C-H (Alkanes)", "C-Cl"]
    },
    "PET (Polyethylene terephthalate)": {
        "key_peaks": [2966, 1713, 1408, 1340, 1240, 1095, 1018, 872, 725],
        "description": "Ester C=O at 1713; aromatic C=C; C-O stretch at 1240, 1095",
        "functional_groups": ["C=O (Esters)", "C=C (Aromatic)", "C-O (Alcohols, Ethers, Esters)"]
    },
    "PMMA (Polymethyl methacrylate)": {
        "key_peaks": [2995, 2950, 1730, 1435, 1240, 1190, 1145, 987, 840, 750],
        "description": "Ester C=O at 1730; C-O stretching at 1240, 1190, 1145",
        "functional_groups": ["C-H (Alkanes)", "C=O (Esters)", "C-O (Alcohols, Ethers, Esters)"]
    },
    "PA (Nylon/Polyamide)": {
        "key_peaks": [3300, 2935, 2860, 1640, 1540, 1465, 1370, 1265, 1200, 930, 690],
        "description": "N-H stretch at 3300; amide I (C=O) at 1640; amide II (N-H) at 1540",
        "functional_groups": ["N-H (Amines)", "C=O (Amides)", "N-H (Amides)"]
    },
    "PC (Polycarbonate)": {
        "key_peaks": [2970, 1770, 1593, 1503, 1410, 1365, 1225, 1190, 1160, 1080, 1015, 830],
        "description": "Carbonate C=O at 1770; aromatic C=C at 1593, 1503",
        "functional_groups": ["C=O (Carbonyl)", "C=C (Aromatic)", "C-O (Alcohols, Ethers, Esters)"]
    },
    "ABS (Acrylonitrile Butadiene Styrene)": {
        "key_peaks": [3025, 2920, 2237, 1601, 1493, 1452, 966, 756, 698],
        "description": "Nitrile C≡N at 2237; aromatic peaks at 3025, 1601, 1493; butadiene C=C at 966",
        "functional_groups": ["C≡N (Nitriles)", "C-H (Aromatic)", "C=C (Aromatic)", "C=C (Alkenes)"]
    },
    "PU (Polyurethane)": {
        "key_peaks": [3330, 2960, 2870, 1730, 1700, 1535, 1220, 1075],
        "description": "N-H stretch at 3330; urethane C=O at 1730; N-H bend at 1535",
        "functional_groups": ["N-H (Amines)", "C=O (Carbonyl)", "C-O (Alcohols, Ethers, Esters)"]
    },
    "PLA (Polylactic acid)": {
        "key_peaks": [2995, 2945, 1755, 1453, 1360, 1185, 1085, 1045, 870],
        "description": "Ester C=O at 1755; C-O stretch at 1185, 1085",
        "functional_groups": ["C=O (Esters)", "C-O (Alcohols, Ethers, Esters)"]
    },
    "PVOH (Polyvinyl alcohol)": {
        "key_peaks": [3300, 2940, 1420, 1330, 1090, 1045, 916, 848],
        "description": "O-H stretch at 3300; C-O stretch at 1090",
        "functional_groups": ["O-H (Alcohols)", "C-O (Alcohols, Ethers, Esters)"]
    },
    "EVA (Ethylene-vinyl acetate)": {
        "key_peaks": [2917, 2849, 1738, 1463, 1370, 1236, 1020, 720],
        "description": "C-H stretch; vinyl acetate C=O at 1738; C-O at 1236",
        "functional_groups": ["C-H (Alkanes)", "C=O (Esters)", "C-O (Alcohols, Ethers, Esters)"]
    },
    "EVOH (Ethylene-vinyl alcohol)": {
        "key_peaks": [3300, 2918, 2849, 1420, 1330, 1096, 1045, 848],
        "description": "O-H stretch at 3300; C-H alkane stretching; C-O at 1096",
        "functional_groups": ["O-H (Alcohols)", "C-H (Alkanes)", "C-O (Alcohols, Ethers, Esters)"]
    },
    "PBT (Polybutylene terephthalate)": {
        "key_peaks": [2960, 2870, 1713, 1505, 1410, 1265, 1095, 1018, 730],
        "description": "Ester C=O at 1713; aromatic C=C; C-O stretch",
        "functional_groups": ["C=O (Esters)", "C=C (Aromatic)", "C-O (Alcohols, Ethers, Esters)"]
    }
}


def get_reference_database():
    """Returns the complete reference database"""
    return {
        "functional_groups": FTIR_REFERENCE_DATABASE,
        "polymers": POLYMER_SIGNATURES
    }
