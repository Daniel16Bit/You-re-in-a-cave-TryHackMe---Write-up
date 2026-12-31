# Recruit (TryHackMe)

> Writeup available in two languages / Writeup disponível em dois idiomas:
> [English](writeup/writeup-en.md) | [Português](writeup/writeup-pt-br.md)

| | |
|---|---|
| **Room** | [tryhackme.com/room/recruitwebchallenge](https://tryhackme.com/room/recruitwebchallenge) (Premium) |
| **Difficulty / Dificuldade** | Medium |
| **Tags** | `web` · `file-read` · `sqli` · `sqlmap` |
| **Theme / Tema** | Recruitment portal / Portal de recrutamento |

## Read it / Leia

| Language / Idioma | File / Arquivo |
|---|---|
| 🇧🇷 Português | [`writeup/writeup-pt-br.md`](writeup/writeup-pt-br.md) |
| 🇬🇧 English | [`writeup/writeup-en.md`](writeup/writeup-en.md) |

Screenshots / Prints: [`images/`](images/)

## About / Sobre

**EN:** A web room built around an HR portal. An exposed mail log says where the credentials are, and the rest is finding out how to reach them. The writeup explains the reasoning behind each step, including the tests that didn't work.

**PT:** Room web em torno de um portal de RH. Um log de e-mail exposto conta onde estão as credenciais, e o resto é descobrir como chegar até elas. O writeup explica o raciocínio por trás de cada passo, incluindo os testes que não funcionaram.

**Exploitation chain / Cadeia de exploração:**

```text
exposed mail.log  →  file:// in file.php  →  config.php source  →  login as hr
                  →  SQL injection in search  →  users table dump  →  login as admin
```

## Note on flags / Nota sobre as flags

**EN:** Flags, passwords and answers are redacted (`[REDACTED]`). The text still explains how to solve every step, so try the room first.

**PT:** Flags, senhas e respostas estão censuradas (`[REDACTED]`). Mesmo assim, o texto explica como resolver cada etapa, então tente a room antes de ler.

## Author / Autor

Daniel: [TryHackMe](https://tryhackme.com/p/Daniel8bit) · [GitHub](https://github.com/Daniel16Bit)
