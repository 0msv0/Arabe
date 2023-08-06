# StandardSerializer

StandardSerializer inherits from serializers.Serializer.

## validate
This function overwrite the validate function of Serializer class.

When .is_valid() called for serialized_data, this function will be called.

```
 serialized_data = serializer(data=data)
    if not serialized_data.is_valid():
        return False
```

## to_internal_value
When this method is called, the validation is done manually.

## validate
This method is executed when `{serializer}.is_valid()` is called.
This method call check_fields function.

## check_fields
In this method, we check all fields defined in serializer and check it with entered data.
If a variable is null and it is required, it gives an error according to the code of the variable.
And otherwise, the type of the variable is checked in __check_type function.

## check_type
In this method, if our input type is not from the list and its number is one,
we remove it from the list and then check its type. If it has wrong type,
it gives an error according to the code of the variable.

## convert_type
As same as check_type, we check its number and if that type is not list, we remove it from
list. Then we convert its type based on the type defined in the serializer. If one of the inputs is
not in the serializer, it will be removed from our input list.

## check_choices
Check all inputs is in our choices, If it is not in our choices, it will give an error according to its code.

# CustomFields
We create custom fields inherited from `serializers.{type}Field` and add type and code to it.
Now we can define type to check it in check_type method and code to raise error with this code.

# ListSerializer
This class inherited from StandardSerializer and add page_index, page_sort, sort_field and sort_mode to it.
We must use this class when our response will be list.