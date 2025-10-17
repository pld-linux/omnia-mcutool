Summary:	Utility for Turris Omnia's MCU
Name:		omnia-mcutool
Version:	0.2
Release:	1
License:	GPL v2+
Group:		Applications/System
Source0:	https://gitlab.nic.cz/turris/omnia-mcutool/-/archive/%{version}/%{name}-%{version}.tar.bz2
# Source0-md5:	b96e31f884b9e22eaa6cea040a618eb2
URL:		https://gitlab.nic.cz/turris/omnia-mcutool
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Utility for flashing Turris Omnia's MCU firmware and otherwise
interact with the MCU on the board.

%prep
%setup -q

%build
%{__make} \
	CC="%{__cc}" \
	CFLAGS="%{rpmcflags}" \
	CPPFLAGS="%{rpmcppflags} -DMCUTOOL_VERSION='\"%{version}\"'" \
	LDFLAGS="%{rpmldflags}"

%install
rm -rf $RPM_BUILD_ROOT

install -d $RPM_BUILD_ROOT%{_sbindir}

cp -p omnia-mcutool $RPM_BUILD_ROOT%{_sbindir}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md
%attr(755,root,root) %{_sbindir}/omnia-mcutool
