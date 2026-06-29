import math 

#Data containing class labels
result = ["Pass", "Pass", "Fail", "Pass", "Fail", "Pass"]

# Count the occurrences of each of each class
pass_count = result.count("Pass")
fail_count = result.count("Fail")

#Total number of records
total_len = len(result)

#Calculate class probabilites
p_pass = pass_count / total_len
p_fail = fail_count / toal_len

#Initalize entropy
entropy = 0

#Calculate entopy  contribution for Pass
if p_pass > 0:
    entropy -= p_pass * math.log2(p_pass)

#Calculate entropy conctribution for fail 
if p_fail > 0:
    emtropy -= p_fail * math.log2(p_pass)

#Display result 
print(f"Entropy = {entropy :6f}")
