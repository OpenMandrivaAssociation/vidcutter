%define	debug_package	%{nil}
%define _empty_manifest_terminate_build 0

Summary:	FFmpeg based video cutter & joiner with a modern PyQt5 GUI
Name:		vidcutter
Version:	6.0.5.3
Release:	3
Group:		Video
License:	GPL-3.0-or-later
Url:		https://vidcutter.ozmartians.com
Source0:	https://github.com/ozmartian/vidcutter/archive/%{version}/vidcutter-%{version}.tar.gz
Patch0:	vidcutter-6.0.5.3-fix-python-shebangs.patch
BuildRequires:	python-qt5-devel >= 5.15.11-3
BuildRequires:	pkgconfig(mpv)
BuildRequires:	pkgconfig(python3)
BuildRequires:	python%{pyver}dist(setuptools)
Requires:	ffmpeg
Requires:	mediainfo
Requires:	mpv
Requires:	python-opengl
Requires:	python-qt5 >= 5.15.11-3
Requires:	python-qt5-opengl >= 5.15.11-3
Requires:	python%{pyver}dist(setuptools)

%description
FFmpeg based video cutter & joiner with a modern PyQt5 GUI.
It focuses on getting the job done using tried and true tech in its arsenal
via mpv and FFmpeg.

%files
%doc README.md LICENSE CHANGELOG
%{_bindir}/%{name}
%{py3_platsitedir}/%{name}
%{python_sitearch}/vidcutter-*.*info
#{_datadir}/appdata/*.appdata.xml
%{_datadir}/applications/*.desktop
#{_datadir}/mime/packages/x-%%{name}.xml
#_datadir}/pixmaps/%%{name}.svg
%{_iconsdir}/hicolor/*/apps/*
#{_iconsdir}/hicolor/scalable/apps/%%{name}.svg
%{_datadir}/metainfo/com.ozmartians.VidCutter.appdata.xml
%{_datadir}/mime/packages/com.ozmartians.VidCutter.xml

#--------------------------------------------------------------

%prep
%autosetup -p1

rm -rf %{name}.egg-info
sed -i "s/pypi/fedora/" "%{name}/__init__.py"


%build
%py_build


%install
%py_install

pushd %{buildroot}%{py3_platsitedir}/%{name}
	find . -type f -name "*.py" -exec chmod 0755 {} \;
	chmod 0644 resources.py
	chmod 0644 about.py
	chmod 0644 libs/__init__.py
	chmod 0644 libs/iso639.py
popd
