#!/usr/bin/env python3
"""One Perfect Dish: Ayam Taliwang (Lombok, Indonesia).

Prints exactly one recipe — one dish, complete, ready to cook.
Deterministic: the output is a fixed string, so every run prints
byte-identical text. No network, no randomness, no files read or
written, standard library only. Runs on Python 3.13 (and 3.12).
"""

RECIPE = """\
ONE PERFECT DISH
================
Ayam Taliwang — Lombok's Fire-Grilled Chicken
with Plecing Kangkung (Water Spinach in Chilli-Lime Sambal)

From the night markets of Mataram, Lombok: a young free-range chicken
butterflied flat, rubbed with a blazing red chilli paste, grilled over
charcoal until the edges char, and basted again and again with the same
fiery sauce until it turns sticky, smoky and lacquered. It is served
with plecing kangkung — just-wilted water spinach tossed in a raw
tomato-chilli sambal — and a mound of steamed rice to catch the heat.
One chicken, one grill, one unforgettable dinner.

Serves 4  |  Prep 30 minutes  |  Cook 40 minutes  |  Heat: hot, but you
control it  |  No special equipment beyond a grill, a blender and a pan
(a hot oven broiler works too)


INGREDIENTS
-----------

For the chicken
  1 whole young free-range chicken (ayam kampung), about 900 g – 1 kg
  1 lime, halved
  1 tsp fine sea salt

For the taliwang paste (bumbu taliwang)
  8 red bird's eye chillies (cabe rawit merah), stems removed
  5 large red chillies (cabe merah keriting), roughly chopped
  8 shallots (about 100 g), peeled
  5 garlic cloves, peeled
  3 candlenuts (kemiri), lightly toasted in a dry pan
  1 tsp shrimp paste (terasi), toasted until fragrant
  2 cm lesser galangal (kencur), peeled
  1 tsp palm sugar (gula merah), finely shaved
  1 tsp fine sea salt
  2 tbsp neutral oil, for frying the paste
  100 ml coconut milk

For the plecing kangkung
  2 large bunches water spinach (kangkung), about 300 g, leaves and
    tender stems only, cut into 8 cm lengths
  5 red bird's eye chillies
  3 large red chillies
  2 shallots
  1 garlic clove
  1 medium tomato (about 100 g), quartered
  1 tsp shrimp paste (terasi), toasted
  1 lime, juiced (about 1 tbsp)
  1/2 tsp fine sea salt
  1/2 tsp palm sugar

To serve
  Steamed jasmine rice, for 4
  1 lime, cut into wedges
  The remaining taliwang sauce, for spooning over


METHOD
------

1. Flatten the chicken. With kitchen shears, cut along both sides of
   the backbone and remove it. Turn the chicken skin-side up and press
   firmly on the breastbone until it lies flat. Score the thighs and
   drumsticks twice with a sharp knife, cutting just into the meat.
   Rub all over with the halved lime and the salt, then leave for
   15 minutes. Rinse and pat very dry — dry skin is what chars and
   crisps.

2. Make the paste. Put the chillies, shallots, garlic, candlenuts,
   shrimp paste, galangal, palm sugar and salt in a blender with
   2 tablespoons of water. Blend to a smooth, thick paste, scraping
   down the sides once or twice. It should be vivid red and smell
   sharp and garlicky.

3. Fry the paste. Heat the oil in a wok or wide pan over medium heat.
   Add the paste and fry, stirring constantly, for 5 minutes, until it
   darkens a shade, smells sweet and roasted, and the oil begins to
   separate at the edges. Pour in the coconut milk and simmer for
   3 minutes more, until the sauce is thick enough to coat a spoon.
   This is your basting sauce and your serving sauce — set half aside
   in a small bowl for the table.

4. Grill the chicken. Light a charcoal grill (or heat the oven broiler
   to 200 C / 400 F). Lay the chicken skin-side down and grill for
   15 minutes without moving it, so the skin sets and chars at the
   edges. Turn, brush generously with the basting sauce, and grill
   10 minutes more. Turn once more, skin-side down again, baste
   again, and grill a final
   8–10 minutes, basting once more halfway through, until the skin is
   deep mahogany and lacquered, the juices at the thigh run clear,
   and a thermometer in the thickest part reads 74 C / 165 F.
   Total grilling time: about 35 minutes. If the edges blacken too
   fast, move the chicken to a cooler part of the grill — charred is
   good, burnt is not.

5. Make the plecing while the chicken grills. Bring a large pot of
   salted water to a rolling boil. Drop in the kangkung and blanch for
   exactly 2 minutes, until just wilted but still bright green. Lift
   out, plunge into cold water for 30 seconds, then drain well and
   squeeze gently. Pound or blend the chillies, shallots, garlic,
   tomato, shrimp paste, lime juice, salt and palm sugar into a coarse
   raw sambal. Toss with the drained kangkung just before serving.

6. Rest and serve. Rest the chicken for 5 minutes, then cut into
   8 pieces. Spoon the reserved sauce over the top. Serve on a platter
   with the plecing kangkung, steamed rice and lime wedges, and put
   the extra sambal on the table — people will want more.


WHY IT WORKS
------------
The lime-and-salt rub is the Lombok trick: it firms the skin so it
can take the full heat of the charcoal without tearing. Frying the
paste before it ever meets the chicken cooks out the raw edge of the
chilli and shallot and lets the coconut milk round the fire into
something glossy and spoonable. And the plecing is not a garnish —
its cold, sour, crunchy bite is the dish's counterweight, the reason
you can keep eating something this hot.

COOK'S NOTES
------------
- Heat control: for a milder version, use 4 bird's eye chillies
  instead of 8 and seed the large red chillies. For the full Lombok
  experience, keep all 8 and add 2 more.
- No charcoal? A gas grill on high, or the oven broiler with the
  chicken on a rack 15 cm from the element, gives the same char —
  baste just as often so the sauce, not the skin, takes the heat.
- Can't find lesser galangal (kencur)? Use 1 cm fresh ginger plus a
  pinch of ground white pepper. Can't find candlenuts? One
  macadamia nut each is the closest substitute.
- The paste keeps 3 days in the fridge and freezes well — make a
  double batch and the next Ayam Taliwang is 20 minutes away.
- Leftovers: the grilled chicken keeps 2 days in the fridge. Reheat
  it under the broiler for 5 minutes with a fresh brush of sauce so
  the skin crisps again instead of steaming soft in the microwave.
"""


def main() -> None:
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
