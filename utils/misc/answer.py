

def beer_sel(product_num: int, beer: dict):
    counter = 0
    beer_selection = dict()

    for i_prodict, product_alc in beer.items():
        if counter != product_num:
            counter += 1
            beer_selection[i_prodict] = f"{product_alc}%"

    return beer_selection
