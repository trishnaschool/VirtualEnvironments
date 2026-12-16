import numpy
import random as rnd

import streamlit as sl
sl.write("THE AWESOME NUMBER GENERATOR!!!!")
if sl.button("button"):
    sl.write("Random number:", rnd.randint(0, 10))