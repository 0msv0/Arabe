# validate_data
This decorator first call `{serializer}.is_valid()` to validate entered data. Then call convert_params so that
the variables are converted to their entered type in the serializer.
