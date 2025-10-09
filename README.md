# What this repository is all about
This is my repository of useful utility functions. These can be used as ingredients in various projects. I try to include functions that are used often. I also include a test folder that includes various test functions I have used while developing different modules in this repository. (You may want to perform additional tests as well)

# Brief overview of packages and functions

## Package - urlmon

### page_checker.url_valid()   
Checks whether a provided url is valid or invalid. While URL response codes within the [200,400) range are indicated as valid (i.e. return value is True), all other conditions are treated as invalid (i.e., return value False) including any URL timeout greater the 5 seconds (by default)   

### page_checker.multi_url_validation()   
Checks whether a list of provided urls are valid or invalid. Function returns the list of the valid URLs only. This function calls page_checker.url_valid() internally.

## Package - dectools
**Summary:** This package includes decorators to help with testing as well as various utility functions.

### decors.assert_notifier()   
It displays the name of the function when an assertion in that function fails. It also reprints the assertion error function to the user. This decorator can be used with any function that has assertion in it.
