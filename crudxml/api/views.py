from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.utils.decorators import method_decorator
from django.views import View
from .models import Product
from .middleware import XMLResponse
import json
from django.core.exceptions import ValidationError
from django.db import IntegrityError


@method_decorator(csrf_exempt, name='dispatch')
class ProductCRUDView(View):
    
    def get(self, request, product_id=None):
        try:
            if product_id:
                # Get single product
                product = Product.objects.get(id=product_id)
                data = {
                    'product': {
                        'id': product.id,
                        'name': product.name,
                        'description': product.description,
                        'price': str(product.price),
                        'created_at': product.created_at.isoformat(),
                        'updated_at': product.updated_at.isoformat()
                    }
                }
            else:
                # Get all products
                products = Product.objects.all()
                data = {
                    'products': []
                }
                for product in products:
                    data['products'].append({
                        'id': product.id,
                        'name': product.name,
                        'description': product.description,
                        'price': str(product.price),
                        'created_at': product.created_at.isoformat(),
                        'updated_at': product.updated_at.isoformat()
                    })
            
            return XMLResponse(data)
        
        except Product.DoesNotExist:
            error_data = {
                'error': {
                    'message': f'Product with id {product_id} not found',
                    'code': 'NOT_FOUND'
                }
            }
            return XMLResponse(error_data, status=404)
        
        except Exception as e:
            error_data = {
                'error': {
                    'message': str(e),
                    'code': 'INTERNAL_ERROR'
                }
            }
            return XMLResponse(error_data, status=500)
    
    def post(self, request):
        try:
            if not hasattr(request, 'xml_data') or not request.xml_data:
                error_data = {
                    'error': {
                        'message': 'XML data required',
                        'code': 'INVALID_REQUEST'
                    }
                }
                return XMLResponse(error_data, status=400)
            
            xml_data = request.xml_data
            
            # Extract product data from XML
            # Check if data is nested under 'product' or at root level
            if 'product' in xml_data:
                product_data = xml_data.get('product', {})
            else:
                product_data = xml_data
            
            name = product_data.get('name')
            description = product_data.get('description')
            price = product_data.get('price')
            
            if not name or not description or not price:
                error_data = {
                    'error': {
                        'message': 'Missing required fields: name, description, price',
                        'code': 'VALIDATION_ERROR'
                    }
                }
                return XMLResponse(error_data, status=400)
            
            # Create product
            product = Product.objects.create(
                name=name,
                description=description,
                price=price
            )
            
            response_data = {
                'success': {
                    'message': 'Product created successfully',
                    'product': {
                        'id': product.id,
                        'name': product.name,
                        'description': product.description,
                        'price': str(product.price),
                        'created_at': product.created_at.isoformat(),
                        'updated_at': product.updated_at.isoformat()
                    }
                }
            }
            
            return XMLResponse(response_data, status=201)
        
        except ValidationError as e:
            error_data = {
                'error': {
                    'message': str(e),
                    'code': 'VALIDATION_ERROR'
                }
            }
            return XMLResponse(error_data, status=400)
        
        except IntegrityError as e:
            error_data = {
                'error': {
                    'message': 'Database integrity error',
                    'code': 'INTEGRITY_ERROR'
                }
            }
            return XMLResponse(error_data, status=400)
        
        except Exception as e:
            error_data = {
                'error': {
                    'message': str(e),
                    'code': 'INTERNAL_ERROR'
                }
            }
            return XMLResponse(error_data, status=500)
    
    def put(self, request, product_id):
        try:
            if not hasattr(request, 'xml_data') or not request.xml_data:
                error_data = {
                    'error': {
                        'message': 'XML data required',
                        'code': 'INVALID_REQUEST'
                    }
                }
                return XMLResponse(error_data, status=400)
            
            product = Product.objects.get(id=product_id)
            xml_data = request.xml_data
            
            # Extract product data from XML
            # Check if data is nested under 'product' or at root level
            if 'product' in xml_data:
                product_data = xml_data.get('product', {})
            else:
                product_data = xml_data
            
            name = product_data.get('name')
            description = product_data.get('description')
            price = product_data.get('price')
            
            # Update fields if provided
            if name:
                product.name = name
            if description:
                product.description = description
            if price:
                product.price = price
            
            product.save()
            
            response_data = {
                'success': {
                    'message': 'Product updated successfully',
                    'product': {
                        'id': product.id,
                        'name': product.name,
                        'description': product.description,
                        'price': str(product.price),
                        'created_at': product.created_at.isoformat(),
                        'updated_at': product.updated_at.isoformat()
                    }
                }
            }
            
            return XMLResponse(response_data)
        
        except Product.DoesNotExist:
            error_data = {
                'error': {
                    'message': f'Product with id {product_id} not found',
                    'code': 'NOT_FOUND'
                }
            }
            return XMLResponse(error_data, status=404)
        
        except ValidationError as e:
            error_data = {
                'error': {
                    'message': str(e),
                    'code': 'VALIDATION_ERROR'
                }
            }
            return XMLResponse(error_data, status=400)
        
        except Exception as e:
            error_data = {
                'error': {
                    'message': str(e),
                    'code': 'INTERNAL_ERROR'
                }
            }
            return XMLResponse(error_data, status=500)
    
    def delete(self, request, product_id):
        try:
            product = Product.objects.get(id=product_id)
            product.delete()
            
            response_data = {
                'success': {
                    'message': f'Product with id {product_id} deleted successfully'
                }
            }
            
            return XMLResponse(response_data)
        
        except Product.DoesNotExist:
            error_data = {
                'error': {
                    'message': f'Product with id {product_id} not found',
                    'code': 'NOT_FOUND'
                }
            }
            return XMLResponse(error_data, status=404)
        
        except Exception as e:
            error_data = {
                'error': {
                    'message': str(e),
                    'code': 'INTERNAL_ERROR'
                }
            }
            return XMLResponse(error_data, status=500)
