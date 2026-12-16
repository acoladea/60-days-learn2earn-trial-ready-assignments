from day34_module6 import incorrect_transform_name
from day34_module6 import correct_transform_name

##### Regression Test bug ####################
assert incorrect_transform_name(" ")    is None, "Empty name should return None"

##### Fixed Version Test ##########
assert correct_transform_name(" ")      is None, "Empty name should return None"
assert correct_transform_name(" ada  ") == "Ada", "' ada  ' should return Ada"