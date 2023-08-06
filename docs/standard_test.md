# Test

For create test, create tests folder in app.

In this folder, add object_creator.py and the folders where the test files are to be written.

## object_creator.py

create object creator for each model in app. the name of function must be `{model}_object_creator`.

In that function, get `data: dict, faker: bool, seed: int, num: int`

data: This data set instead of fake or default data.

faker: When faker is True, random fake data set in model object.

seed: When seed set in function, faker will return same data in multiple call.

num: Number of object to be created

First we set default variables. after that create faker object then select object variables from data,
faker or default variables and add created object to list.

At the end. if num == 1, return created object and if num != 1, return list of objects

## Test folders

In test folders, create tests_cases.py and test file.

### Test File

In test file, We create a class that inherits from StandardTest.

We define setUpTestData function. In this function, create objects we need to use in out tests.

After that we define our test functions. test function name must be `test_{method}_...`

in that function, call self.create_request with url reverse.

example:

```pyhton
    def test_get_article(self):
        self.create_request('article:article')
```

In this case, standard test will call article:article url with get method and run test_get_article test cases.

### test_cases.py

In this file we define our test cases. We create list of dicts with name same as function name we define in test file.

In dicts, we define title, data and response.

data is the data we send to the api.
In response, we check all variable we want.

`_status_code` : check response status_code.

`_success`: check response data to check response is success or not.

`_message`: check response message.

`_data`: check with all the response data.

`_array`: if response data is array. get num object in array and check the value of field, we define in test case.

```
'_array': {'num': 1, 'field': 'title', 'value': 'test'}
```

# StandardTest

## create_user

This function get user with phone or create user with random or entered phone and fake specifications.

## create_admin_user

Create or get user with create_user function and set user admin.

## create_model_object

This function get object_type. object_type created by appname and model name. after that with object_type import that
model creator function and call that.

## get_test_case

This function import test cases with filename and function name we call.

## create_module_path

This function convert path with `/` to module_path with `.`

## assert_response

Check the response with expected response.

## create_request

First get calling path and function name and get method from second word from function name.
after that we request to that api and check the response.