# How the pictures are made

The phone and the trunk are not drawings and not live 3D. They are photographs of a scene built in Blender, rendered on the processor with Cycles, frame by frame. The page plays the frames.

`lib.py` holds the helpers. `phone.py` is the red phone and `film.py` shoots it. `trunk.py` is the room, the trunk and the eight things, `kfilm.py` shoots the opening and `port.py` takes one portrait of each thing. `cass.py` is the cassette. `conv.py`, `convk.py` and `convx.py` turn the shots into small WebP files in `tools/film`. `tx.html` draws the letters, the slate, the kite and the cloth. `lid.html` draws the paper inside the lid. `pts.py` writes down where the camera saw the name plate, so the name can be painted on it.

You need Python and the `bpy` package. The folder paths at the top of `lib.py` and the `conv` files point at the machine these were made on, so change them first. One frame takes about a minute on four cores.

Everything in the scenes was made here. No bought models, no downloaded photographs.
