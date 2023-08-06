# StandardResponse

## build_response
Create response with set variables and return response

# Response*
These classes inherited from StandardResponse.

## Response400

### get_error
In serializer validation, if an error occurs. The error is always sent as a list. So we convert remove it from list if 
its number is one.

## Response200
If you send query_set and serializer, it will serialize data and return serialized data and paginate object, otherwise 
the data will set directly.

## serialize_data
This method handle sort, paginate, data_callback_func. If pagination is true. It means that our data is list.
When we set data_callback_func, it will modify serialized data.

## manage_sort
This function will be sort the query set according to sort_field and sort_mode

## manage_pagination
In this function, we set page_index and page_size. In page_size get min between entered page_size and maximum page_size.
Then get query_set from db and create paginate obj and return it.