# StandardApi

StandardApi inherits from APIView.

In this class, first we define start_time and __params in constructor.

## check_params
This function check if __params is None, set __params as dict and get params from data and query param.

This function only run 1 time because next time __params is dict and not None.

## get_params
Only call check_params function and return __params.

## set_params
Replace __params with new dict.

## get_param
Get param from __params with key and return it.

## response_*
Create class from Response* and call build_response function. This function return
created response as Response class.