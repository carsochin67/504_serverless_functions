import requests, json
import functions_framework
@functions_framework.http
def hello_http(request):
    """HTTP Cloud Function.
    Args:
        request (flask.Request): The request object.
        <https://flask.palletsprojects.com/en/1.1.x/api/#incoming-request-data>
    Returns:
        The response text, or any set of values that can be turned into a
        Response object using `make_response`
        <https://flask.palletsprojects.com/en/1.1.x/api/#flask.make_response>.
    """
    request_json = request.get_json(silent=True)
    request_args = request.args

    if request_json and 'total_bilirubin' in request_json:
        name = request_json['total_bilirubin']
    elif request_args and 'total_bilirubin' in request_args:
        name = request_args['total_bilirubin']
    else:
        total_bilirubin = 'please enter a value'
        
    total_bilirubin = total_bilirubin.astype(int)

    if total_bilirubin >= 5:
        total_bilirubin_value = 'normal'
    else:
        total_bilirubin_value = 'abnormal or cannot process'

    response_string = f'bilirubin value entered: {total_bilirubin}. Interpretation: {total_bilirubin_value}'
   
    return print("Bilirubin vlaue entered interpretation: {}".format (total_bilirubin_value))
