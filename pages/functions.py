from pymol import cmd

AA1 = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D",
    "CYS": "C", "GLN": "Q", "GLU": "E", "GLY": "G",
    "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K",
    "MET": "M", "PHE": "F", "PRO": "P", "SER": "S",
    "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V",
    "SEC": "U", "PYL": "O",
    "MSE": "M",
    "UNK": "X"
}


def export_seq_ss_from_sssel(selection="all", outfile="seq_for_cobalt.fasta"):
    """
    Usa las selecciones internas de PyMOL:
      ss h -> hélices (H)
      ss s -> láminas (S)
      resto -> coil (C)
    y genera un FASTA:
      >REF_SEQ
      <secuencia>
      >REF_SS
      <H/S/C>
    """

    # Modelo base para obtener orden de residuos
    model = cmd.get_model(selection)
    if not model.atom:
        print("No atoms in selection:", selection)
        return

    # Lista de residuos únicos en orden
    residues = []
    seen = set()
    for a in model.atom:
        key = (a.model, a.chain, a.resi)
        if key in seen:
            continue
        seen.add(key)
        residues.append((a.model, a.chain, a.resi, a.resn))

    # Construir sets de residuos que están en hélices / láminas
    helix_atoms = cmd.get_model(f"({selection}) and ss h").atom
    sheet_atoms = cmd.get_model(f"({selection}) and ss s").atom

    helix_res = set()
    sheet_res = set()

    for a in helix_atoms:
        helix_res.add((a.model, a.chain, a.resi))
    for a in sheet_atoms:
        sheet_res.add((a.model, a.chain, a.resi))

    seq = []
    ssq = []
    n_H = n_S = n_C = 0

    for model_name, chain, resi, resn in residues:
        aa1 = AA1.get(resn.upper(), "X")
        seq.append(aa1)

        key = (model_name, chain, resi)
        if key in helix_res:
            s = "H"
            n_H += 1
        elif key in sheet_res:
            s = "S"
            n_S += 1
        else:
            s = "C"
            n_C += 1

        ssq.append(s)

    seq_str = "".join(seq)
    ss_str = "".join(ssq)

    with open(outfile, "w") as f:
        f.write(">REF_SEQ\n")
        f.write(seq_str + "\n")
        f.write(">REF_SS\n")
        f.write(ss_str + "\n")

    print(f"Archivo generado: {outfile}")
    print(f"Residuos: total={len(seq_str)}, H={n_H}, S={n_S}, C={n_C}")


cmd.extend("export_seq_ss_from_sssel", export_seq_ss_from_sssel)


def extract_seq(filename, target_id):
    seq = []
    capture = False

    with open(filename, "r") as f:
        for line in f:
            line = line.rstrip()

            if line.startswith(">"):
                parts = line.split("|")
                # parts[1] = ID between the pipes
                if len(parts) >= 3 and parts[1] == target_id:
                    capture = True
                    seq = []
                else:
                    capture = False
                continue

            if capture:
                seq.append(line.replace(" ", ""))

    return "".join(seq)


def apply_gaps_expand(ref_seq, mod_seq):
    result = []
    mod_i = 0  # índice para mod_seq

    for r in ref_seq:
        if r == "-":
            # mantener el gap
            result.append("-")
        else:
            # insertar siguiente carácter de mod_seq si queda,
            # si no, rellenar con gap
            if mod_i < len(mod_seq):
                result.append(mod_seq[mod_i])
                mod_i += 1
            else:
                result.append("-")

    return "".join(result)


def build_domain_sequence_numbered(length, ranges, char_bg="-"):
    seq = [char_bg] * length

    for domain_number, (start, end) in enumerate(ranges, start=1):
        for i in range(start - 1, end):
            seq[i] = str(domain_number)

    return "".join(seq)
