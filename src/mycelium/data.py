"""Curated ingredient substrate for :mod:`mycelium`.

The database is intentionally small enough to audit by hand and rich enough for
practical pantry improvisation. Edges are inferred at runtime from shared flavor
compounds, cuisines, categories, and a short list of known culinary affinities.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, FrozenSet, Mapping, Tuple


@dataclass(frozen=True)
class Ingredient:
    """A node in the flavor mycelium graph."""

    name: str
    category: str
    cuisines: FrozenSet[str]
    flavors: FrozenSet[str]
    compounds: FrozenSet[str]
    decomposition: str
    dishes: Tuple[str, ...]


def ing(name: str, category: str, cuisines, flavors, compounds, decomposition: str, dishes) -> Ingredient:
    return Ingredient(name, category, frozenset(cuisines), frozenset(flavors), frozenset(compounds), decomposition, tuple(dishes))


INGREDIENTS: Dict[str, Ingredient] = {
    "tomato": ing("tomato", "vegetable", ["italian", "mexican", "mediterranean"], ["sweet", "acidic", "umami"], ["glutamate", "citral", "hexenal"], "Roast soft tomatoes into sauce, shakshuka base, or tomato jam.", ["pasta pomodoro", "salsa", "panzanella"]),
    "basil": ing("basil", "herb", ["italian", "thai", "mediterranean"], ["herbal", "sweet", "peppery"], ["linalool", "eugenol", "terpene"], "Blend bruised basil with oil into pesto or herb drizzle.", ["pesto", "caprese", "thai basil stir fry"]),
    "garlic": ing("garlic", "allium", ["italian", "chinese", "mexican", "indian"], ["pungent", "savory", "sweet"], ["allicin", "sulfur", "glutamate"], "Confit sprouting cloves or mince into marinades and soups.", ["aglio e olio", "garlic fried rice", "sofrito"]),
    "onion": ing("onion", "allium", ["french", "indian", "mexican", "middle eastern"], ["sweet", "pungent", "savory"], ["sulfur", "pyruvate", "glutamate"], "Caramelize tired onions for jam, soup, or frittata base.", ["onion soup", "curry base", "tacos"]),
    "lemon": ing("lemon", "fruit", ["mediterranean", "middle eastern", "italian"], ["acidic", "bright", "bitter"], ["limonene", "citral", "acid"], "Zest before juicing; preserve spent halves in salt or syrup.", ["lemon vinaigrette", "tagine", "piccata"]),
    "lime": ing("lime", "fruit", ["mexican", "thai", "vietnamese"], ["acidic", "bright", "floral"], ["limonene", "citral", "acid"], "Juice wrinkled limes into quick pickles, agua fresca, or dressing.", ["ceviche", "pad thai", "guacamole"]),
    "cilantro": ing("cilantro", "herb", ["mexican", "thai", "indian", "vietnamese"], ["herbal", "citrusy", "green"], ["decanal", "linalool", "aldehyde"], "Chop stems into salsa or chutney; freeze leaves in oil.", ["salsa verde", "pho garnish", "chutney"]),
    "parsley": ing("parsley", "herb", ["mediterranean", "french", "middle eastern"], ["herbal", "green", "peppery"], ["apiol", "pinene", "chlorophyll"], "Turn wilting parsley into tabbouleh, chimichurri, or green sauce.", ["tabbouleh", "gremolata", "chimichurri"]),
    "ginger": ing("ginger", "spice", ["chinese", "indian", "thai", "japanese"], ["spicy", "warm", "citrusy"], ["gingerol", "zingiberene", "terpene"], "Slice fibrous ginger for tea, broth, or pickle brine.", ["stir fry", "dal", "ginger scallion noodles"]),
    "soy sauce": ing("soy sauce", "condiment", ["japanese", "chinese", "korean"], ["salty", "umami", "fermented"], ["glutamate", "pyrazine", "maltol"], "Use the last drops to season pan sauces, eggs, or roasted vegetables.", ["teriyaki", "fried rice", "ramen"]),
    "miso": ing("miso", "condiment", ["japanese"], ["umami", "salty", "fermented"], ["glutamate", "kojic", "maltol"], "Whisk aging miso into butter, soup, glaze, or salad dressing.", ["miso soup", "miso eggplant", "miso butter pasta"]),
    "mushroom": ing("mushroom", "fungus", ["italian", "japanese", "french"], ["earthy", "umami", "meaty"], ["glutamate", "guanylate", "octenol"], "Roast wrinkled mushrooms hard or simmer stems into stock.", ["mushroom risotto", "ramen", "duxelles"]),
    "parmesan": ing("parmesan", "dairy", ["italian"], ["salty", "umami", "nutty"], ["glutamate", "butyrate", "tyrosine"], "Save rinds for broths, beans, risotto, and tomato sauce.", ["cacio e pepe", "risotto", "caesar salad"]),
    "mozzarella": ing("mozzarella", "dairy", ["italian"], ["milky", "mild", "salty"], ["lactone", "butyrate"], "Bake drying mozzarella into gratins or stuffed vegetables.", ["pizza", "caprese", "baked pasta"]),
    "olive oil": ing("olive oil", "fat", ["mediterranean", "italian", "middle eastern"], ["fruity", "peppery", "fatty"], ["oleuropein", "polyphenol", "fat"], "Use older oil for cooking, confit, croutons, or herb preservation.", ["vinaigrette", "pasta", "hummus"]),
    "butter": ing("butter", "fat", ["french", "american", "indian"], ["rich", "milky", "sweet"], ["diacetyl", "lactone", "fat"], "Brown leftover butter solids for nutty sauces or baking.", ["beurre blanc", "cookies", "dal makhani"]),
    "chili": ing("chili", "spice", ["mexican", "thai", "indian", "korean"], ["spicy", "fruity", "smoky"], ["capsaicin", "pyrazine", "terpene"], "Toast stale dried chiles; infuse flakes into oil or vinegar.", ["salsa roja", "curry", "chili crisp"]),
    "cumin": ing("cumin", "spice", ["mexican", "indian", "middle eastern"], ["earthy", "warm", "bitter"], ["cuminaldehyde", "pyrazine", "terpene"], "Bloom older cumin in fat to revive aroma for beans or rice.", ["tacos", "dal", "hummus"]),
    "coriander seed": ing("coriander seed", "spice", ["indian", "middle eastern", "mexican"], ["citrusy", "warm", "floral"], ["linalool", "pinene", "terpene"], "Toast and grind fading seeds into spice blends or pickles.", ["curry", "dukkah", "pickle brine"]),
    "coconut milk": ing("coconut milk", "pantry", ["thai", "indian", "caribbean"], ["creamy", "sweet", "fatty"], ["lactone", "fat", "methyl ketone"], "Freeze leftovers in cubes for curries, oats, or smoothies.", ["green curry", "korma", "coconut rice"]),
    "rice": ing("rice", "grain", ["japanese", "chinese", "mexican", "indian"], ["starchy", "neutral", "sweet"], ["starch", "maltol"], "Fry day-old rice, make congee, arancini, or rice pudding.", ["fried rice", "risotto", "biryani"]),
    "pasta": ing("pasta", "grain", ["italian", "american"], ["starchy", "neutral", "wheaty"], ["starch", "maltol"], "Bake leftover pasta into frittata, casserole, or pasta salad.", ["spaghetti", "mac and cheese", "pasta salad"]),
    "bread": ing("bread", "grain", ["french", "italian", "middle eastern"], ["wheaty", "toasty", "sweet"], ["maltol", "pyrazine", "starch"], "Turn stale bread into crumbs, croutons, panzanella, or strata.", ["bruschetta", "panzanella", "bread pudding"]),
    "potato": ing("potato", "vegetable", ["american", "indian", "french"], ["earthy", "starchy", "mild"], ["starch", "pyrazine"], "Mash, roast, or make hash from sprouting potatoes after trimming.", ["hash", "aloo gobi", "gratin"]),
    "carrot": ing("carrot", "vegetable", ["french", "middle eastern", "american"], ["sweet", "earthy", "woody"], ["beta-carotene", "terpene", "ionone"], "Roast bendy carrots or grate into slaw, fritters, or soup.", ["mirepoix", "carrot soup", "tagine"]),
    "celery": ing("celery", "vegetable", ["french", "american", "italian"], ["green", "bitter", "salty"], ["phthalide", "apiol", "chlorophyll"], "Simmer limp celery in stock or dice into sofrito and salads.", ["mirepoix", "tuna salad", "stock"]),
    "bell pepper": ing("bell pepper", "vegetable", ["mexican", "italian", "spanish"], ["sweet", "green", "fruity"], ["pyrazine", "hexenal", "capsicum"], "Char wrinkled peppers for romesco, fajitas, or relish.", ["fajitas", "peperonata", "romesco"]),
    "eggplant": ing("eggplant", "vegetable", ["mediterranean", "middle eastern", "indian"], ["earthy", "bitter", "creamy"], ["chlorogenic", "saponin"], "Roast soft eggplant into baba ganoush, curry, or caponata.", ["baba ganoush", "ratatouille", "baingan bharta"]),
    "zucchini": ing("zucchini", "vegetable", ["italian", "mediterranean", "american"], ["mild", "green", "sweet"], ["hexenal", "water", "chlorophyll"], "Grate oversized zucchini into fritters, bread, soup, or pasta sauce.", ["ratatouille", "zucchini bread", "fritters"]),
    "spinach": ing("spinach", "leafy green", ["indian", "italian", "american"], ["green", "earthy", "mineral"], ["chlorophyll", "oxalate", "glutamate"], "Wilt tired spinach into dal, pasta, eggs, or green soup.", ["saag", "spinach pasta", "omelet"]),
    "kale": ing("kale", "leafy green", ["american", "italian", "portuguese"], ["green", "bitter", "earthy"], ["isothiocyanate", "chlorophyll", "sulfur"], "Massage wilting kale for salad or simmer into soup and beans.", ["kale salad", "caldo verde", "ribollita"]),
    "apple": ing("apple", "fruit", ["american", "french", "middle eastern"], ["sweet", "acidic", "fruity"], ["malic acid", "ester", "hexenal"], "Cook bruised apples into compote, chutney, cake, or pan sauce.", ["apple slaw", "tarte tatin", "chutney"]),
    "pear": ing("pear", "fruit", ["french", "italian", "american"], ["sweet", "floral", "fruity"], ["ester", "linalool", "sorbitol"], "Poach soft pears or dice into salad, chutney, and oatmeal.", ["pear salad", "poached pears", "pizza bianca"]),
    "banana": ing("banana", "fruit", ["american", "caribbean", "thai"], ["sweet", "creamy", "tropical"], ["isoamyl acetate", "ester", "lactone"], "Freeze spotted bananas for smoothies or bake into banana bread.", ["banana bread", "smoothie", "fritters"]),
    "chicken": ing("chicken", "protein", ["american", "chinese", "mexican", "french"], ["savory", "mild", "meaty"], ["inosinate", "fat", "maillard"], "Shred leftovers into soup, tacos, fried rice, or salad.", ["roast chicken", "chicken tacos", "stir fry"]),
    "tofu": ing("tofu", "protein", ["chinese", "japanese", "korean", "thai"], ["mild", "nutty", "creamy"], ["soy protein", "isoflavone", "glutamate"], "Crumble leftover tofu into scramble, mapo-style sauce, or dumplings.", ["mapo tofu", "miso soup", "tofu stir fry"]),
    "egg": ing("egg", "protein", ["american", "french", "japanese", "chinese"], ["rich", "sulfur", "savory"], ["sulfur", "fat", "lecithin"], "Hard-boil older eggs or bind leftovers into frittata and fried rice.", ["omelet", "carbonara", "tamago"]),
    "chickpea": ing("chickpea", "legume", ["middle eastern", "indian", "mediterranean"], ["nutty", "earthy", "starchy"], ["starch", "saponin", "pyrazine"], "Roast leftover chickpeas or mash into hummus, fritters, or curry.", ["hummus", "chana masala", "falafel"]),
    "black bean": ing("black bean", "legume", ["mexican", "caribbean", "american"], ["earthy", "starchy", "savory"], ["starch", "pyrazine", "saponin"], "Refry leftover beans, blend into soup, patties, or dip.", ["black bean tacos", "bean soup", "rice bowl"]),
    "lentil": ing("lentil", "legume", ["indian", "middle eastern", "french"], ["earthy", "nutty", "starchy"], ["starch", "pyrazine", "saponin"], "Turn leftover lentils into patties, soup, salad, or dal stuffing.", ["dal", "lentil soup", "mujadara"]),
    "yogurt": ing("yogurt", "dairy", ["indian", "middle eastern", "mediterranean"], ["tangy", "creamy", "acidic"], ["lactic acid", "diacetyl", "fat"], "Use tangy yogurt in marinades, flatbread dough, raita, or dressing.", ["raita", "tzatziki", "marinade"]),
    "feta": ing("feta", "dairy", ["mediterranean", "middle eastern"], ["salty", "tangy", "creamy"], ["lactic acid", "butyrate", "salt"], "Crumble drying feta into baked grains, salads, or whipped dip.", ["greek salad", "spanakopita", "whipped feta"]),
    "cheddar": ing("cheddar", "dairy", ["american", "british"], ["salty", "sharp", "nutty"], ["butyrate", "tyrosine", "fat"], "Melt drying cheddar into sauce, biscuits, strata, or quesadillas.", ["mac and cheese", "grilled cheese", "quesadilla"]),
    "peanut": ing("peanut", "nut", ["thai", "chinese", "american", "west african"], ["nutty", "sweet", "roasty"], ["pyrazine", "fat", "maltol"], "Toast stale peanuts for sauce, brittle, garnish, or noodle topping.", ["satay", "dan dan noodles", "peanut stew"]),
    "sesame": ing("sesame", "seed", ["japanese", "middle eastern", "korean", "chinese"], ["nutty", "roasty", "bitter"], ["sesamol", "pyrazine", "fat"], "Toast aging sesame seeds or blend into tahini-style sauce.", ["tahini", "gomae", "sesame noodles"]),
    "honey": ing("honey", "sweetener", ["middle eastern", "american", "mediterranean"], ["sweet", "floral", "sticky"], ["fructose", "phenolic", "ester"], "Loosen crystallized honey into glazes, dressings, tea, or granola.", ["honey glaze", "baklava", "vinaigrette"]),
    "vinegar": ing("vinegar", "condiment", ["french", "chinese", "american", "italian"], ["acidic", "sharp", "fermented"], ["acetic acid", "ester"], "Use near-empty vinegar for quick pickles, pan sauce, or wilted greens.", ["vinaigrette", "quick pickles", "sweet sour sauce"]),
    "mustard": ing("mustard", "condiment", ["french", "american", "indian"], ["sharp", "pungent", "bitter"], ["isothiocyanate", "sinigrin", "acid"], "Whisk leftover mustard into dressing, glaze, deviled eggs, or marinade.", ["vinaigrette", "deviled eggs", "mustard chicken"]),
    "fish sauce": ing("fish sauce", "condiment", ["thai", "vietnamese", "filipino"], ["salty", "umami", "fermented"], ["glutamate", "amine", "salt"], "Use drops in soups, marinades, sauces, or caramelized dressings.", ["nuoc cham", "pad thai", "larb"]),
    "mint": ing("mint", "herb", ["middle eastern", "thai", "american"], ["cool", "herbal", "sweet"], ["menthol", "terpene", "linalool"], "Bruised mint becomes tea, chutney, herb salad, or syrup.", ["mint chutney", "tabbouleh", "mojito"]),
    "scallion": ing("scallion", "allium", ["chinese", "korean", "japanese", "mexican"], ["green", "pungent", "sweet"], ["sulfur", "chlorophyll", "allicin"], "Regrow roots; char wilted tops or make scallion oil.", ["scallion pancakes", "ramen garnish", "salsa"]),
}

KNOWN_AFFINITIES = {
    frozenset(("tomato", "basil")), frozenset(("tomato", "mozzarella")), frozenset(("tomato", "garlic")),
    frozenset(("lime", "cilantro")), frozenset(("lime", "chili")), frozenset(("cilantro", "chili")),
    frozenset(("ginger", "soy sauce")), frozenset(("garlic", "ginger")), frozenset(("soy sauce", "sesame")),
    frozenset(("miso", "mushroom")), frozenset(("mushroom", "parmesan")), frozenset(("parmesan", "pasta")),
    frozenset(("cumin", "coriander seed")), frozenset(("cumin", "black bean")), frozenset(("chickpea", "cumin")),
    frozenset(("coconut milk", "chili")), frozenset(("coconut milk", "ginger")), frozenset(("fish sauce", "lime")),
    frozenset(("peanut", "chili")), frozenset(("peanut", "lime")), frozenset(("yogurt", "cucumber")),
    frozenset(("feta", "spinach")), frozenset(("egg", "cheddar")), frozenset(("egg", "rice")),
    frozenset(("bread", "tomato")), frozenset(("olive oil", "lemon")), frozenset(("vinegar", "mustard")),
    frozenset(("honey", "mustard")), frozenset(("apple", "cheddar")), frozenset(("pear", "feta")),
    frozenset(("mint", "yogurt")), frozenset(("scallion", "soy sauce")), frozenset(("tofu", "soy sauce")),
}

# Cucumber is intentionally not in INGREDIENTS; it verifies that missing known
# affinities do not break graph construction.

DISH_TEMPLATES = {
    "italian": ["pasta", "risotto", "panzanella", "frittata"],
    "mexican": ["tacos", "rice bowl", "salsa", "quesadilla"],
    "thai": ["curry", "noodle salad", "larb-style bowl", "stir fry"],
    "japanese": ["rice bowl", "miso soup", "teriyaki plate", "ramen"],
    "chinese": ["fried rice", "stir fry", "noodle bowl", "dumpling filling"],
    "indian": ["dal", "curry", "chutney bowl", "spiced rice"],
    "middle eastern": ["grain bowl", "hummus plate", "herb salad", "flatbread"],
    "mediterranean": ["grain salad", "mezze plate", "roasted vegetables", "pasta"],
    "french": ["omelet", "gratin", "pan sauce", "soup"],
    "american": ["hash", "sandwich", "casserole", "salad"],
}

SYMBIOTIC_ARCHETYPES = (
    frozenset(("salty", "acidic", "fatty")),
    frozenset(("umami", "acidic", "herbal")),
    frozenset(("sweet", "spicy", "acidic")),
    frozenset(("earthy", "nutty", "bright")),
    frozenset(("creamy", "spicy", "fermented")),
)
