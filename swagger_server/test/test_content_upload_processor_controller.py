# coding: utf-8

from __future__ import absolute_import

from flask import json
from six import BytesIO

from swagger_server.models.bad_keys_result import BadKeysResult  # noqa: E501
from swagger_server.test import BaseTestCase


class TestContentUploadProcessorController(BaseTestCase):
    """ContentUploadProcessorController integration test stubs"""

    def test_check_content(self):
        """Test case for check_content

        
        """
        body = 'body_example'
        response = self.client.open(
            '/api/checkContent',
            method='POST',
            data=json.dumps(body),
            content_type='application/json')
        self.assert200(response,
                       'Response body is : ' + response.data.decode('utf-8'))


if __name__ == '__main__':
    import unittest
    unittest.main()
