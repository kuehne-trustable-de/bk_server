import connexion
import six

from swagger_server.models.bad_keys_result import BadKeysResult  # noqa: E501
from swagger_server import util


def check_content(body):  # noqa: E501
    """check_content

     # noqa: E501

    :param body: 
    :type body: dict | bytes

    :rtype: BadKeysResult
    """
    if connexion.request.is_json:
        body = str.from_dict(connexion.request.get_json())  # noqa: E501
    return 'do some magic!'
