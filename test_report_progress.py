from day33_module6 import report_progress

assert report_progress(0, "Ini", "ST-001")    is None, "Zero should return None"
assert report_progress(50, "", "ST-001")      is None, "Empty name should return None"
assert report_progress(50, "", "")            is None, "Empty Learner_ID should return None"
assert report_progress(50, "Ini", "ST-002")   == "in progress", "valid minutes less than target should return 'in progress'"
assert report_progress(60, "Ini", "ST-002")   == "target achieved", "minutes equal to or above value should return target achieved"