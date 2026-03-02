from xml.etree import ElementTree as ET
from django.http import HttpResponse
from django.utils.deprecation import MiddlewareMixin
import json


class XMLMiddleware(MiddlewareMixin):
    def process_request(self, request):
        if request.content_type == 'application/xml' or request.content_type == 'text/xml':
            if request.body:
                try:
                    request.xml_data = self.parse_xml(request.body)
                except ET.ParseError:
                    return HttpResponse(
                        '<?xml version="1.0" encoding="UTF-8"?><error><message>Invalid XML format</message></error>',
                        content_type='application/xml',
                        status=400
                    )
            else:
                request.xml_data = None
        else:
            request.xml_data = None
        return None

    def process_response(self, request, response):
        if hasattr(response, 'xml_data'):
            response.content = response.xml_data
            response['Content-Type'] = 'application/xml'
        return response

    def parse_xml(self, xml_string):
        if isinstance(xml_string, bytes):
            xml_string = xml_string.decode('utf-8')
        root = ET.fromstring(xml_string)
        return self.xml_to_dict(root)

    def xml_to_dict(self, element):
        result = {}
        for child in element:
            if len(child) > 0:
                result[child.tag] = self.xml_to_dict(child)
            else:
                result[child.tag] = child.text or ''
        return result


class XMLResponse(HttpResponse):
    def __init__(self, data, status=200):
        xml_data = self.dict_to_xml(data)
        super().__init__(xml_data, content_type='application/xml', status=status)

    def dict_to_xml(self, data, root_tag=None):
        if root_tag is None:
            root_tag = 'response'
        
        root = ET.Element(root_tag)
        
        if isinstance(data, dict):
            for key, value in data.items():
                child = ET.SubElement(root, key)
                if isinstance(value, dict):
                    child.text = str(value) if not isinstance(value, dict) else ''
                    if isinstance(value, dict):
                        for sub_key, sub_value in value.items():
                            sub_child = ET.SubElement(child, sub_key)
                            sub_child.text = str(sub_value) if sub_value is not None else ''
                else:
                    child.text = str(value) if value is not None else ''
        elif isinstance(data, list):
            for item in data:
                item_element = ET.SubElement(root, 'item')
                if isinstance(item, dict):
                    for key, value in item.items():
                        child = ET.SubElement(item_element, key)
                        child.text = str(value) if value is not None else ''
                else:
                    item_element.text = str(item) if item is not None else ''
        else:
            root.text = str(data) if data is not None else ''
        
        return ET.tostring(root, encoding='unicode', xml_declaration=True)