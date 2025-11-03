import http.client
import os
import unittest
from urllib.request import urlopen
import urllib.error

import pytest

BASE_URL = os.environ.get("BASE_URL")
DEFAULT_TIMEOUT = 2  # in secs


@pytest.mark.api
class TestApi(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(BASE_URL, "URL no configurada (recuerda exportar BASE_URL)")
        self.assertTrue(len(BASE_URL) > 8, "URL no válida (recuerda exportar BASE_URL)")

    def test_api_add(self):
        url = f"{BASE_URL}/calc/add/2/2"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(
            response.status, http.client.OK, f"Error en la petición API a {url}"
        )
        data_text = response.read().decode('utf-8')
        self.assertEqual(float(data_text), 4.0)

    # Pruebas añadidas para la actividad

    # Pruebas de éxito
    def test_api_substract(self):
        url = f"{BASE_URL}/calc/substract/5/3"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        data_text = response.read().decode('utf-8')
        self.assertEqual(float(data_text), 2.0)

    def test_api_multiply(self):
        url = f"{BASE_URL}/calc/multiply/3/5"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        data_text = response.read().decode('utf-8')
        self.assertEqual(float(data_text), 15.0)

    def test_api_divide(self):
        url = f"{BASE_URL}/calc/divide/10/2"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        data_text = response.read().decode('utf-8')
        self.assertEqual(float(data_text), 5.0)

    def test_api_power(self):
        url = f"{BASE_URL}/calc/power/2/3"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        data_text = response.read().decode('utf-8')
        self.assertEqual(float(data_text), 8.0)

    def test_api_sqrt(self):
        url = f"{BASE_URL}/calc/sqrt/9"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        data_text = response.read().decode('utf-8')
        self.assertEqual(float(data_text), 3.0)

    def test_api_log10(self):
        url = f"{BASE_URL}/calc/log10/100"
        response = urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(response.status, http.client.OK)
        data_text = response.read().decode('utf-8')
        self.assertEqual(float(data_text), 2.0)

    # Pruebas de error 
    def test_api_divide_by_zero(self):
        url = f"{BASE_URL}/calc/divide/10/0"
        with self.assertRaises(urllib.error.HTTPError) as e:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(e.exception.code, http.client.BAD_REQUEST)
        error_message = e.exception.read().decode('utf-8')
        self.assertIn("Division by zero", error_message)

    def test_api_sqrt_negative(self):
        url = f"{BASE_URL}/calc/sqrt/-9"
        with self.assertRaises(urllib.error.HTTPError) as e:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(e.exception.code, http.client.BAD_REQUEST)
        error_message = e.exception.read().decode('utf-8')
        self.assertIn("math domain error", error_message)

    def test_api_log10_zero(self):
        url = f"{BASE_URL}/calc/log10/0"
        with self.assertRaises(urllib.error.HTTPError) as e:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(e.exception.code, http.client.BAD_REQUEST)
        error_message = e.exception.read().decode('utf-8')
        self.assertIn("math domain error", error_message)

    def test_api_add_nan(self):
        url = f"{BASE_URL}/calc/add/10/hello"
        with self.assertRaises(urllib.error.HTTPError) as e:
            urlopen(url, timeout=DEFAULT_TIMEOUT)
        self.assertEqual(e.exception.code, http.client.BAD_REQUEST)
        error_message = e.exception.read().decode('utf-8')
        self.assertIn("Operator cannot be converted to number", error_message)
