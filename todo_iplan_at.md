
# Database iplan_at

[baremos] Baremo *** Baremos : contract_id:fk name:varchar(255) value:decimal(8,2) model:varchar(255)

[bims] Bim *** Bims : user_id:fk plan_id:fk description:varchar(999) intermediate_work_id:fk

[budgets] Budget *** Budgets : user_id:fk baremo_id:fk quantity:decimal(8,2) concept:varchar(999) description:varchar(999) lca:varchar(255) libretto:varchar(255) date_certification:date 
date_invoice:date status:varchar(255) type:varchar(255) budget_id:bigint(20) unsigned budget_type:varchar(255)

[certifications] Certification *** Certifications : user_id:fk baremo_id:fk lca:varchar(255) libretto:varchar(255) quantity:decimal(8,2) creation:date scm:date invoice:date 
certification_id:bigint(20) unsigned certification_type:varchar(255) sub_type:varchar(255) concept:varchar(100) budget_id:fk

[city_halls] CityHall *** CityHalls : user_id:fk formalitie_id:fk dossier_code:int(11) record:varchar(999) name:varchar(999) entry:date last_contact:date requeriment:date 
description_requeriment:varchar(999) approval:date payment_fees:date amount_fees:decimal(10,2) expiration:date extension_request:date extension_approval:date work_start:date work_end:date 
observations:longtext project_collection:date answer:date expiration_extension:date end_formalitie:date

[closings] Closing *** Closings : user_id:fk month:date

[contacts] Contact *** Contacts : date:date observations:varchar(4000) contact_id:bigint(20) unsigned contact_type:varchar(255)

[contracts] Contract *** Contracts : name:varchar(255) active:tinyint(1)

[control_contractors] ControlContractor *** ControlContractors : work_id:fk contractor:varchar(255) lcl_contractor:varchar(255) certification_presented:decimal(14,2) concept:varchar(255) 
delivery:date observations:varchar(4000) mvt:decimal(14,2) me:decimal(14,2) pc:decimal(14,2) unjustified_certification:decimal(14,2) review_iplan:date approval:date 
delivery_certification_approval:date contractor_budget:decimal(14,2)

[deliveries] Delivery *** Deliveries : deadline:date comment_received:date reason:varchar(255) user_id:fk delivery_id:bigint(20) unsigned delivery_type:varchar(255) reason_for_delivery:text

[divisions] Division *** Divisions : name:varchar(255) description:varchar(255)

[employees] Employee *** Employees : name:varchar(255) email:varchar(255) type:varchar(255) active:tinyint(1)

[estimations] Estimation *** Estimations : amount:decimal(10,2) type_id:fk description:text estimation_id:bigint(20) estimation_type:text

[failed_jobs] FailedJob *** FailedJobs : uuid:varchar(255) connection:text queue:text payload:longtext exception:longtext failed_at:timestamp

[formalities] Formality *** Formalities : user_id:fk plan_id:fk code_work:varchar(255) manager_id:fk description:text denomination:varchar(255) installation:varchar(255) type:varchar(255) 
charge:date pickup:date town_planning:tinyint(1) environmental:tinyint(1) expropriation:tinyint(1) permission:tinyint(1) end:date employee_id:fk code_atena:varchar(255) intermediate_work_id:fk

[groups] Group *** Groups : division_id:fk name:varchar(255) description:varchar(255)

[historicals] Historical *** Historicals : user_id:fk observations:text historical_id:bigint(20) unsigned historical_type:varchar(255) date:date communication_channel:text description:text 
delay_involved_in_delivery:int(11)

[holidays] Holiday *** Holidays : day:date division_id:fk

[individuals] Individual *** Individuals : user_id:fk formalitie_id:fk dossier_code:int(11) total_states:int(11) agreement_signed_by_state:int(11) states_expropiation:int(11) 
percentage_states_expropiation:decimal(8,2) agreement_signed_by_proceedings:int(11) states_proceeding_ocupation:int(11) proceedings_ocupation:date agreement_signed_by_ocupations:int(11) 
proceedings_payment:date observations:varchar(999) project_collection:date answer:date expiration_extension:date end_formalitie:date previous_minutes:date

[industries] Industry *** Industries : user_id:fk formalitie_id:fk record:varchar(999) type:varchar(999) request:date requeriment_request:date description_requeriment:longtext 
start_information:date send_allegations:date description_allegations:varchar(999) authorization:date publication:date expiration:date request_ape:date approval_ape:date expiration_ape:date 
request_apm:date dossier_code_apm_1:int(11) authorization_apm:date observations:longtext project_collection:date answer:date expiration_extension:date end_formalitie:date request_apm_2:date 
dossier_code_apm_2:int(11) request_apm_3:date dossier_code_apm_3:int(11) request_apm_end:date dossier_code_apm_end:int(11) authorization_apm_2:date authorization_apm_3:date 
authorization_apm_end:date procedure:varchar(255) start_public_information_dup:date request_dup:date dossier_code_dup:int(11) resolution_dup:date observations_dup:varchar(3000) request_mns:date
authorization_mns:date request_dia:date authorization_dia:date expiration_dia:date request_scope:date dossier_code_environment:int(11) resolution_scope:date expiration_scope:date 
observations_apm:varchar(3000) observations_environment:varchar(3000) payment_public:date end_public_information_dup:date record_aa_ape:varchar(255) request_aa_ape:date 
dossier_code_aa_ape:int(11) start_information_aa_ape:date resolution_aa_ape:date publication_aa_ape:date expiration_aa_ape:date extension_request_aa_ape:date extension_approval_aa_ape:date 
extension_expiration_aa_ape:date start_work_aa_ape:date end_work_aa_ape:date observations_aa_ape:text exemption_request_environment:date exemption_authorization_environment:date 
exemption_observations_environment:text

[intermediate_works] IntermediateWork *** IntermediateWorks : plan_id:fk work_code:varchar(255) description:varchar(255) record_id:fk type_instalation:varchar(255) type_action:varchar(255)

[k_values] KValue *** KValues : contract_id:fk year:varchar(255) value:decimal(8,2) division_id:fk model:varchar(255) start:date end:date

[letters] Letter *** Letters : user_id:fk record_id:fk type:varchar(255) charge:date send:date

[lines] Line *** Lines : user_id:fk plan_id:fk name:varchar(255) tension:varchar(255) type_line:varchar(255) origin:varchar(255) end:varchar(255) longitude:decimal(10,3) tension_nominal:int(11)
type_circuits:int(11) type_drivers:int(11) ground_wires:int(11) optical_ground:int(11) isolation:varchar(255) grounding:varchar(255) foundations:varchar(255) number_props:int(11) 
thermal_capacity:decimal(10,2) drivers_section:varchar(255) type_props:varchar(255) description:varchar(999) intermediate_work_id:fk

[mediations] Mediation *** Mediations : amount:decimal(10,2) type_id:fk description:text mediation_id:bigint(20) mediation_type:text

[migrations] Migration *** Migrations : migration:varchar(255) batch:int(11)

[model_has_permissions] ModelHasPermission *** ModelHasPermissions : permission_id:fk model_type:varchar(255) model_id:bigint(20) unsigned

[model_has_roles] ModelHasRole *** ModelHasRoles : role_id:fk model_type:varchar(255) model_id:bigint(20) unsigned

[organisms] Organism *** Organisms : user_id:fk formalitie_id:fk dossier_code:int(11) record:varchar(999) name:varchar(999) request:date requeriment_request:date description_requeriment:text 
authorization:date expiration:date request_extension:date approval_extension:date expiration_extension:date start:date end:date observations:text project_collection:date answer:date 
end_formalitie:date payment_fees:date

[others] Other *** Others : user_id:fk identifier:varchar(255) type:varchar(255) department:varchar(255) charge:date end:date division_id:fk group_id:fk province_id:fk observations:varchar(999)

[password_resets] PasswordReset *** PasswordResets : email:varchar(255) token:varchar(255)

[permissions] Permission *** Permissions : name:varchar(255) guard_name:varchar(255) description:varchar(999)

[personal_access_tokens] PersonalAccessToken *** PersonalAccessTokens : tokenable_type:varchar(255) tokenable_id:bigint(20) unsigned name:varchar(255) token:varchar(64) abilities:text 
last_used_at:timestamp

[plans] Plan *** Plans : user_id:fk name:varchar(255) description:varchar(255) type_instalation:varchar(255) type_se:varchar(255) type_lat:varchar(255) division_id:fk group_id:fk province_id:fk
technical_id:fk boss_id:fk delivery:date origin:varchar(255) origin_mandatory:varchar(255) record_id:fk plan_type:varchar(255)

[projects] Project *** Projects : edrd_id:fk topography:varchar(255) end_topography:date designer_id:fk type_project:varchar(255) charge:date delivery:date end_memory:date finalized_plans:date 
description:varchar(999) project_id:bigint(20) unsigned project_type:varchar(255) planned_delivery:date start_project:date project_commitment:date

[provinces] Province *** Provinces : group_id:fk name:varchar(255) description:varchar(255)

[rating_pauses] RatingPause *** RatingPauses : rating_id:fk start:timestamp end:timestamp

[ratings] Rating *** Ratings : user_id:fk record_id:fk technical_id:fk file_description:varchar(999) valuation_type:varchar(255) file_type:varchar(255) installation_description:varchar(255) 
request_entry:date status:varchar(255) viability_nd:date viability_request:date viability_received:date coordinator_review:varchar(255) send_valuation:date reception_comments:date 
send_economic_valuation:date approval:date charge_four:date comments:varchar(999) need_visit:tinyint(1) date_visit:date type_work:varchar(255) canceled:tinyint(1) leisurely:tinyint(1) 
viability_division_lines:date line_id:fk set_id:fk date_elaboration_start:timestamp strategic_material:decimal(10,2) execution_work:decimal(10,2) projects_permissions:decimal(10,2) 
scope:varchar(255)

[records] Record *** Records : user_id:fk division_id:fk group_id:fk province_id:fk file_code:varchar(255) status:varchar(255) charge:date send:date type:varchar(255) origin:varchar(255) 
observations:varchar(999) technical_id:fk

[requirements] Requirement *** Requirements : expiration:date resolution:date observations:varchar(999) requirement_id:bigint(20) unsigned requirement_type:varchar(255) entry:date

[role_has_permissions] RoleHasPermission *** RoleHasPermissions : permission_id:fk role_id:fk

[roles] Role *** Roles : name:varchar(255) guard_name:varchar(255) description:varchar(999)

[selects] Select *** Selects : name:varchar(255) model:varchar(255) type:varchar(255)

[sessions] Session *** Sessions : user_id:bigint(20) unsigned ip_address:varchar(45) user_agent:text payload:text last_activity:int(11)

[stops] Stop *** Stops : start:date resumption:date reason:varchar(255) user_id:fk stop_id:bigint(20) unsigned stop_type:varchar(255)

[substations] Substation *** Substations : user_id:fk plan_id:fk technology:varchar(255) instalation:varchar(255) setting:varchar(255) tension_at:varchar(255) tension_mt:varchar(255) 
power:decimal(10,2) grounded_type:varchar(255) name:varchar(255) description:varchar(999) work_code:text intermediate_work_id:fk

[systems] System *** Systems : user_id:fk plan_id:fk type_installation:varchar(255) type_work:varchar(255) charge:date site:varchar(255) ads:varchar(255) atlante:varchar(255) wbs:varchar(255) 
odm:varchar(255) project_agp:varchar(255) protocol_agp:varchar(255) end:date work_id:fk stop:tinyint(1) comments:varchar(999) technical_id:fk lcl:text intermediate_work_id:fk

[team_invitations] TeamInvitation *** TeamInvitations : team_id:fk email:varchar(255) role:varchar(255)

[team_user] TeamUser *** TeamUsers : team_id:bigint(20) unsigned user_id:bigint(20) unsigned role:varchar(255)

[teams] Team *** Teams : user_id:bigint(20) unsigned name:varchar(255) personal_team:tinyint(1)

[users] User *** Users : name:varchar(255) email:varchar(255) email_verified_at:timestamp password:varchar(255) two_factor_secret:text two_factor_recovery_codes:text remember_token:varchar(100)
current_team_id:bigint(20) unsigned profile_photo_path:varchar(2048)

[validations] Validation *** Validations : user_id:fk record_id:fk result:varchar(255) resolution:date charge:date observations:varchar(255)

[visits] Visit *** Visits : work_id:fk technical_id:fk programming:date realization:date send_report:date link_sharepoint:text

[works] Work *** Works : user_id:fk plan_id:fk type:varchar(255) description:varchar(255) description_installation:varchar(255) type_action:varchar(255) boss_id:fk director_id:fk 
archaeologist_id:fk supervisor_id:fk surveyor_id:fk permissions_ok:tinyint(1) materials_ok:tinyint(1) planning:tinyint(1) last_review_planning:date active:tinyint(1) assignment:date 
stakeout_record:date contractor_implantation:date mt:date oc:date me:date cyp:date pes:date lcl:varchar(255) stop:tinyint(1) reason_stop:varchar(255) work_code:varchar(500) start:date 
status:varchar(255) intermediate_work_id:fk

✅ Diagrama generado en /Users/milena/workspaces/WorkSpacePython/PROJECTS/splytin_mcp/gen/databases/assets/iplan_at.drawio
📋 Total tablas: 54
🔗 Total relaciones FK: 90
