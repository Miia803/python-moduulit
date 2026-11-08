def inventaario(tavarat):
    print("sinulle on seuraavat tavarat:")
    for tavara in tavarat:
        print("-" + tavara)
        return

    reppu = ["miekka", "kilpi", "jousi", "nuolet"]
    inventaario(reppu)
    reppu.append("taikasauva")
    inventaario(reppu)
    