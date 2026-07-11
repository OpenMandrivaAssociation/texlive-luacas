%global tl_name luacas
%global tl_revision 67247

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0.2
Release:	%{tl_revision}.1
Summary:	A computer algebra system for users of LuaLaTeX
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/luacas
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luacas.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luacas.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a portable computer algebra system capable of
symbolic computation, written entirely in Lua, designed for use in
LuaLaTeX. Features include: arbitrary-precision integer and rational
arithmetic, factoring of univariate polynomials over the rationals and
finite fields, number theoretic algorithms, symbolic differentiation and
integration, and more. The target audience for this package are
mathematics students, instructors, and professionals who would like some
ability to perform basic symbolic computations within LaTeX without the
need for laborious and technical setup.

