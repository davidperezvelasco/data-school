# El permiso efectivo es permitir menos denegar: una denegación explícita
# gana a cualquier concesión, venga de donde venga.
concesiones = {("analista", "s3:GetObject", "datos/ventas/*"),
               ("analista", "s3:PutObject", "datos/ventas/*")}
denegaciones = {("analista", "s3:PutObject", "datos/ventas/*")}

def puede(rol, accion, recurso):
    if (rol, accion, recurso) in denegaciones:
        return False
    return (rol, accion, recurso) in concesiones

print("leer ventas:", puede("analista", "s3:GetObject", "datos/ventas/*"))      # -> leer ventas: True
print("escribir ventas:", puede("analista", "s3:PutObject", "datos/ventas/*"))  # -> escribir ventas: False
print("leer otras:", puede("analista", "s3:GetObject", "datos/otras/*"))        # -> leer otras: False