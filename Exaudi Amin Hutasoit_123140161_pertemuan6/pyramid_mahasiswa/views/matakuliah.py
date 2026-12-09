from pyramid.httpexceptions import (
    HTTPBadRequest,
    HTTPNotFound,
)
from pyramid.view import view_config

from ..models import Matakuliah


def _parse_positive_int(value, field_name):
    """Memvalidasi bahwa nilai bertipe integer dan bernilai lebih dari nol."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f'Field {field_name} harus bertipe integer!')
    if value <= 0:
        raise ValueError(f'Field {field_name} harus lebih dari 0!')
    return value


@view_config(route_name='matakuliah_list', renderer='json')
def matakuliah_list(request):
    """View untuk mengambil semua data matakuliah."""
    dbsession = request.dbsession
    matakuliahs = dbsession.query(Matakuliah).order_by(Matakuliah.id.asc()).all()
    return {'matakuliahs': [mk.to_dict() for mk in matakuliahs]}


@view_config(route_name='matakuliah_detail', renderer='json')
def matakuliah_detail(request):
    """View untuk melihat detail satu matakuliah berdasarkan ID."""
    dbsession = request.dbsession
    matakuliah_id = request.matchdict['id']
    matakuliah = dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()

    if matakuliah is None:
        return HTTPNotFound(
            json_body={'error': f'Matakuliah dengan ID {matakuliah_id} tidak ditemukan'}
        )

    return {'matakuliah': matakuliah.to_dict()}


@view_config(route_name='matakuliah_add', request_method='POST', renderer='json')
def matakuliah_add(request):
    """View untuk menambahkan matakuliah baru dari payload JSON."""
    try:
        json_data = request.json_body

        required_fields = ['kode_mk', 'nama_mk', 'sks', 'semester']
        for field in required_fields:
            if (
                field not in json_data
                or json_data[field] is None
                or json_data[field] == ''
            ):
                return HTTPBadRequest(
                    json_body={'error': f'Field {field} wajib diisi!'}
                )

        sks = _parse_positive_int(json_data['sks'], 'sks')
        semester = _parse_positive_int(json_data['semester'], 'semester')

        matakuliah = Matakuliah(
            kode_mk=json_data['kode_mk'],
            nama_mk=json_data['nama_mk'],
            sks=sks,
            semester=semester,
        )

        dbsession = request.dbsession
        dbsession.add(matakuliah)
        dbsession.flush()

        return {'success': True, 'matakuliah': matakuliah.to_dict()}
    except Exception as e:
        return HTTPBadRequest(json_body={'error': str(e)})


@view_config(route_name='matakuliah_update', request_method='PUT', renderer='json')
def matakuliah_update(request):
    """View untuk mengupdate data matakuliah berdasarkan ID."""
    dbsession = request.dbsession
    matakuliah_id = request.matchdict['id']
    matakuliah = dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()

    if matakuliah is None:
        return HTTPNotFound(
            json_body={'error': f'Matakuliah dengan ID {matakuliah_id} tidak ditemukan'}
        )

    try:
        json_data = request.json_body

        if 'kode_mk' in json_data:
            if not json_data['kode_mk']:
                return HTTPBadRequest(
                    json_body={'error': 'Field kode_mk tidak boleh kosong!'}
                )
            matakuliah.kode_mk = json_data['kode_mk']

        if 'nama_mk' in json_data:
            if not json_data['nama_mk']:
                return HTTPBadRequest(
                    json_body={'error': 'Field nama_mk tidak boleh kosong!'}
                )
            matakuliah.nama_mk = json_data['nama_mk']

        if 'sks' in json_data:
            matakuliah.sks = _parse_positive_int(json_data['sks'], 'sks')

        if 'semester' in json_data:
            matakuliah.semester = _parse_positive_int(
                json_data['semester'], 'semester'
            )

        dbsession.flush()
        return {'success': True, 'matakuliah': matakuliah.to_dict()}
    except Exception as e:
        return HTTPBadRequest(json_body={'error': str(e)})


@view_config(route_name='matakuliah_delete', request_method='DELETE', renderer='json')
def matakuliah_delete(request):
    """View untuk menghapus matakuliah berdasarkan ID."""
    dbsession = request.dbsession
    matakuliah_id = request.matchdict['id']
    matakuliah = dbsession.query(Matakuliah).filter_by(id=matakuliah_id).first()

    if matakuliah is None:
        return HTTPNotFound(
            json_body={'error': f'Matakuliah dengan ID {matakuliah_id} tidak ditemukan'}
        )

    dbsession.delete(matakuliah)
    return {
        'success': True,
        'message': f'Matakuliah dengan ID {matakuliah_id} berhasil dihapus',
    }
