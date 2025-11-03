%define module Bytes-Random-Secure
%undefine _debugsource_packages

Name:		perl-%{module}
Version:	0.29
Release:	1
Summary:	Perl extension to generate cryptographically-secure random bytes
URL:		https://metacpan.org/pod/Bytes::Random::Secure
Source:		https://cpan.org/modules/by-module/Bytes/%{module}-%{version}.tar.gz
License:	Perl (Artistic or GPL)
Group:		Development/Perl
BuildArch:	noarch

BuildRequires:	perl
BuildRequires:	perl(ExtUtils::MakeMaker)
BuildRequires:	perl(Test::More)
BuildRequires:	perl(Math::Random::ISAAC)
BuildRequires:	perl(Crypt::Random::Seed)

%description
Bytes::Random::Secure provides two interfaces for obtaining crypto-quality
random bytes. The simple interface is built around plain functions. For
greater control over the random number generator's seeding, there is an
object-oriented interface that provides much more flexibility.

%prep
%autosetup -p1 -n %{module}-%{version}
perl Makefile.PL INSTALLDIRS=vendor

%build
%make_build

%check
make test

%install
%make_install INSTALLDIRS=vendor

%files
%doc Changes MANIFEST README
%{perl_vendorlib}/*/*
%{_mandir}/man3/*.3pm*
