def find_index_in_tuple(data_tuple, value_to_find):

my_tuple = ('apple', 'banana', 'cherry', 'date', 'fig')

present_value ='cherry'
result_present = find_index_in_tuple(my_tuple, present_value)
print(f"Searching for '{present_value}': {result_present}")
absent_value = 'grape'

result_absent = find_index_in_tuple(my_tuple, absent_value)
print(f"Searching for '{absent_value}':{result_absent}")