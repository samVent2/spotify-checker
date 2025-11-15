#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Spotify Account Checker v1.0
Basado en el script .svb de @YeatTheLegit
Verifica si emails están registrados en Spotify
"""

import requests
from typing import Dict, Tuple, List
import time
import random
from colorama import Fore, Style, init

# Inicializar colorama
init(autoreset=True)

class SpotifyChecker:
    def __init__(self):
        self.session = None
        self.reset_session()
    
    def reset_session(self):
        """Reinicia la sesión con headers realistas"""
        self.session = requests.Session()
        
        # Headers basados en el .svb original
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.217 Safari/537.36',
            'Accept': '*/*',
            'Accept-Encoding': 'gzip, deflate, br',
            'Accept-Language': 'fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7',
            'Origin': 'https://www.spotify.com',
            'Referer': 'https://www.spotify.com/',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'same-site'
        })
    
    def check_email(self, email: str) -> Tuple[str, Dict]:
        """
        Verifica si un email está registrado en Spotify
        Retorna: (status, data)
        status: 'REGISTERED', 'NOT_REGISTERED', 'ERROR'
        """
        try:
            # Resetear sesión
            self.reset_session()
            
            # Delay aleatorio
            time.sleep(random.uniform(0.5, 2))
            
            # URL de la API de validación de Spotify (del .svb)
            url = f"https://spclient.wg.spotify.com/signup/public/v1/account?validate=1&email={email}"
            
            # Hacer petición
            response = self.session.get(url, timeout=15)
            
            # Analizar respuesta según el .svb
            response_text = response.text.lower()
            
            # Verificar si el email ya está registrado
            # Del .svb: "Cette adresse e-mail est déjà associée à un compte."
            # O: {"status":20,"errors":...}
            if 'déjà associée' in response_text or '"status":20' in response_text or '"status": 20' in response_text:
                return 'REGISTERED', {
                    'email': email,
                    'message': 'Email registrado en Spotify'
                }
            
            # Email no registrado
            # Del .svb: {"status":1,...}
            elif '"status":1' in response_text or '"status": 1' in response_text:
                return 'NOT_REGISTERED', {
                    'email': email,
                    'message': 'Email no registrado'
                }
            
            # Rate limit o error temporal
            # Del .svb: {"status":0,"errors":...} o "maximum attempts"
            elif '"status":0' in response_text or 'maximum attempts' in response_text or 'attempts":601' in response_text:
                return 'ERROR', {
                    'email': email,
                    'message': 'Rate limit - espera antes de continuar'
                }
            
            # Respuesta desconocida
            else:
                return 'ERROR', {
                    'email': email,
                    'message': f'Respuesta desconocida: {response.status_code}'
                }
            
        except requests.exceptions.Timeout:
            return 'ERROR', {'email': email, 'message': 'Timeout'}
        except requests.exceptions.RequestException as e:
            return 'ERROR', {'email': email, 'message': f'Error de red: {str(e)[:50]}'}
        except Exception as e:
            return 'ERROR', {'email': email, 'message': f'Error: {str(e)[:50]}'}


def print_banner():
    """Imprime el banner de la herramienta"""
    banner = f"""
{Fore.GREEN}╔═══════════════════════════════════════════════════════╗
║           SPOTIFY EMAIL CHECKER v1.0                  ║
║           Basado en script de @YeatTheLegit           ║
║           Sin necesidad de proxies                    ║
╚═══════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    print(banner)


def load_email_file(filename: str) -> List[str]:
    """Carga el archivo de emails"""
    try:
        with open(filename, 'r', encoding='utf-8', errors='ignore') as f:
            lines = [line.strip() for line in f if line.strip() and not line.startswith('#') and '@' in line]
        return lines
    except FileNotFoundError:
        print(f"{Fore.RED}[ERROR] Archivo no encontrado: {filename}{Style.RESET_ALL}")
        return []
    except Exception as e:
        print(f"{Fore.RED}[ERROR] Error al leer archivo: {e}{Style.RESET_ALL}")
        return []


def split_into_batches(emails: List[str], batch_size: int = 50) -> List[List[str]]:
    """Divide los emails en lotes"""
    batches = []
    for i in range(0, len(emails), batch_size):
        batches.append(emails[i:i + batch_size])
    return batches


def save_result(filename: str, email: str):
    """Guarda los resultados en archivos"""
    try:
        with open(filename, 'a', encoding='utf-8') as f:
            f.write(f"{email}\n")
    except Exception as e:
        print(f"{Fore.RED}[ERROR] No se pudo guardar resultado: {e}{Style.RESET_ALL}")


def countdown_timer(seconds: int, message: str):
    """Muestra un contador regresivo"""
    print(f"\n{Fore.YELLOW}{message}{Style.RESET_ALL}")
    for remaining in range(seconds, 0, -1):
        mins, secs = divmod(remaining, 60)
        timer = f"{mins:02d}:{secs:02d}"
        print(f"{Fore.CYAN}⏳ Esperando: {timer}{Style.RESET_ALL}", end='\r')
        time.sleep(1)
    print(f"{Fore.GREEN}✓ Continuando...{Style.RESET_ALL}" + " " * 30)


def main():
    print_banner()
    
    print(f"{Fore.YELLOW}[INFO] Este checker verifica si emails están registrados en Spotify{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}[INFO] NO intenta hacer login ni acceder a cuentas{Style.RESET_ALL}\n")
    
    # Solicitar archivo de emails
    email_file = input(f"{Fore.YELLOW}[?] Ingresa el nombre del archivo de emails (ej: emails.txt): {Style.RESET_ALL}").strip()
    
    if not email_file:
        print(f"{Fore.RED}[ERROR] Debes ingresar un archivo de emails{Style.RESET_ALL}")
        return
    
    # Cargar emails
    emails = load_email_file(email_file)
    
    if not emails:
        print(f"{Fore.RED}[ERROR] No se pudieron cargar emails del archivo{Style.RESET_ALL}")
        return
    
    # Configuración de lotes
    batch_size = 50
    pause_between_batches = 180  # 3 minutos (más corto que Crunchyroll porque es más simple)
    
    # Dividir en lotes
    batches = split_into_batches(emails, batch_size)
    total_batches = len(batches)
    
    print(f"\n{Fore.CYAN}[INFO] Cargados {len(emails)} emails{Style.RESET_ALL}")
    print(f"{Fore.CYAN}[INFO] Divididos en {total_batches} lotes de {batch_size} emails{Style.RESET_ALL}")
    
    if total_batches > 1:
        print(f"{Fore.YELLOW}[INFO] Habrá pausas de {pause_between_batches // 60} minutos entre lotes{Style.RESET_ALL}")
    
    print(f"{Fore.CYAN}[INFO] Iniciando verificación...{Style.RESET_ALL}\n")
    
    # Contadores globales
    global_stats = {
        'registered': 0,
        'not_registered': 0,
        'errors': 0
    }
    
    checker = SpotifyChecker()
    
    # Procesar cada lote
    for batch_num, batch in enumerate(batches, 1):
        # Mostrar información del lote
        print(f"\n{Fore.GREEN}{'=' * 60}")
        print(f"  LOTE {batch_num}/{total_batches} - Procesando {len(batch)} emails")
        print(f"{'=' * 60}{Style.RESET_ALL}\n")
        
        # Contadores del lote
        batch_stats = {
            'registered': 0,
            'not_registered': 0,
            'errors': 0
        }
        
        # Procesar cada email del lote
        for i, email in enumerate(batch, 1):
            try:
                # Calcular índice global
                global_index = (batch_num - 1) * batch_size + i
                
                # Validar email básico
                if not email or '@' not in email:
                    print(f"{Fore.RED}[{global_index}/{len(emails)}] Email inválido: {email}{Style.RESET_ALL}")
                    continue
                
                print(f"{Fore.CYAN}[{global_index}/{len(emails)}] Verificando: {email}{Style.RESET_ALL}", end=' ')
                
                # Verificar email
                status, data = checker.check_email(email)
                
                if status == 'REGISTERED':
                    batch_stats['registered'] += 1
                    global_stats['registered'] += 1
                    print(f"{Fore.GREEN}✓ REGISTRADO{Style.RESET_ALL}")
                    save_result('registered.txt', email)
                
                elif status == 'NOT_REGISTERED':
                    batch_stats['not_registered'] += 1
                    global_stats['not_registered'] += 1
                    print(f"{Fore.YELLOW}◆ NO REGISTRADO{Style.RESET_ALL}")
                    save_result('not_registered.txt', email)
                
                else:  # ERROR
                    batch_stats['errors'] += 1
                    global_stats['errors'] += 1
                    print(f"{Fore.RED}⚠ ERROR: {data.get('message', 'Desconocido')}{Style.RESET_ALL}")
                    
                    # Si es rate limit, pausar más tiempo
                    if 'rate limit' in data.get('message', '').lower():
                        print(f"{Fore.YELLOW}[!] Rate limit detectado, pausando 60 segundos...{Style.RESET_ALL}")
                        time.sleep(60)
            
            except KeyboardInterrupt:
                print(f"\n\n{Fore.YELLOW}[!] Detenido por el usuario{Style.RESET_ALL}")
                print_final_stats(global_stats)
                return
            except Exception as e:
                print(f"{Fore.RED}[ERROR] {str(e)[:50]}{Style.RESET_ALL}")
                batch_stats['errors'] += 1
                global_stats['errors'] += 1
        
        # Mostrar estadísticas del lote
        print(f"\n{Fore.GREEN}[LOTE {batch_num}] Resultados: ")
        print(f"  Registrados: {batch_stats['registered']} | No registrados: {batch_stats['not_registered']} | "
              f"Errores: {batch_stats['errors']}{Style.RESET_ALL}")
        
        # Pausa entre lotes (excepto en el último)
        if batch_num < total_batches:
            countdown_timer(
                pause_between_batches,
                f"[PAUSA] Esperando {pause_between_batches // 60} minutos antes del siguiente lote..."
            )
    
    # Mostrar estadísticas finales
    print_final_stats(global_stats)


def print_final_stats(stats: Dict):
    """Imprime las estadísticas finales"""
    print(f"\n{Fore.GREEN}╔═══════════════════════════════════════════════════════╗")
    print(f"║                  RESULTADOS FINALES                   ║")
    print(f"╠═══════════════════════════════════════════════════════╣")
    print(f"║  {Fore.GREEN}Registrados: {stats['registered']:<39}{Fore.GREEN}║")
    print(f"║  {Fore.YELLOW}No registrados: {stats['not_registered']:<36}{Fore.GREEN}║")
    print(f"║  {Fore.RED}Errores: {stats['errors']:<44}{Fore.GREEN}║")
    print(f"╚═══════════════════════════════════════════════════════╝{Style.RESET_ALL}\n")
    
    if stats['registered'] > 0:
        print(f"{Fore.GREEN}[✓] Emails registrados guardados en: registered.txt{Style.RESET_ALL}")
    if stats['not_registered'] > 0:
        print(f"{Fore.YELLOW}[◆] Emails no registrados guardados en: not_registered.txt{Style.RESET_ALL}")


if __name__ == '__main__':
    main()
