from ninja import Router
from typing import List
from .models import WaitlistEntry
from django.shortcuts import get_object_or_404

import helpers
from .schemas import WaitlistEntryListSchema,WaitlistEntryDetailSchema,WaitlistEntryCreateSchema

router = Router()


# /api/waitlists/

@router.get("",response=List[WaitlistEntryListSchema],auth=helpers.api_auth_user_required)
def list_wailist_entries(request):
    qs = WaitlistEntry.objects.filter(user=request.user)
    return qs

@router.get("{entry_id}/", response=WaitlistEntryDetailSchema,auth=helpers.api_auth_user_required)
def get_wailist_entry(request, entry_id:int):
    print("Entry ID:", entry_id)  # Debugging statement
    obj = get_object_or_404(
        WaitlistEntry, 
        id=entry_id,
        )
    return obj

@router.post("",response=WaitlistEntryDetailSchema,auth=helpers.api_auth_user_or_annon)
def create_waitlist_entry(request,data: WaitlistEntryCreateSchema):
    
    print("Received data:", data)  # Debugging statement
    obj = WaitlistEntry.objects.create(**data.dict())
    print(request.user)  # Debugging statement
    if request.user.is_authenticated:
        obj.user = request.user
    obj.save()
    return obj
